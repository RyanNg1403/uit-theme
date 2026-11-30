// Checks every scene in hooks/scenes/ against what Claude's Svg element draws: the source
// must be one <svg> document of at most 131072 characters (SvgProps.source), or the app
// shows the palette with no scene. It must also be well-formed XML: an inline <svg>
// forgives mistakes such as a repeated attribute, but the same file loaded as an <img>
// (the /uit-preview thumbnails) does not draw at all.
// Exits non-zero naming each scene that fails.
// Usage: node --experimental-strip-types tools/check_scenes.mjs
import { readdirSync } from 'node:fs'

const LIMIT = 131072

// A small XML well-formedness check for the markup the scene kit writes: tags nest and
// close, no tag repeats an attribute, and attribute values carry no raw < or bare &.
// Returns the first problem found, or ''.
function xmlProblem(svg) {
  const stack = []
  const tag = /<(\/?)([A-Za-z][\w:.-]*)((?:\s+[\w:.-]+\s*=\s*(?:"[^"]*"|'[^']*'))*)\s*(\/?)>/g
  const attr = /([\w:.-]+)\s*=\s*(?:"([^"]*)"|'([^']*)')/g
  let at = 0
  for (let m; (m = tag.exec(svg)); ) {
    const between = svg.slice(at, m.index)
    if (between.includes('<')) return `unparsed markup near character ${at + between.indexOf('<')}: ${svg.slice(at + between.indexOf('<'), at + between.indexOf('<') + 60)}`
    at = tag.lastIndex
    const [, close, name, attrs, selfClose] = m
    if (close) {
      if (stack.pop() !== name) return `</${name}> does not close the open tag, near character ${m.index}`
      continue
    }
    const seen = new Set()
    for (let a; (a = attr.exec(attrs)); ) {
      if (seen.has(a[1])) return `<${name}> repeats the ${a[1]} attribute, near character ${m.index}`
      seen.add(a[1])
      const value = a[2] ?? a[3]
      if (value.includes('<') || /&(?![a-zA-Z]+;|#\d+;|#x[\da-fA-F]+;)/.test(value)) return `<${name}> has a raw < or & in ${a[1]}, near character ${m.index}`
    }
    if (!selfClose) stack.push(name)
  }
  if (svg.slice(at).includes('<')) return `unparsed markup near character ${at}`
  if (stack.length) return `<${stack.at(-1)}> is never closed`
  return ''
}

const dir = new URL('../hooks/scenes/', import.meta.url).pathname
let bad = 0
for (const f of readdirSync(dir).filter(f => f.endsWith('.ts')).sort()) {
  const svg = (await import(`${dir}${f}`)).SCENE
  const shape = svg.length <= LIMIT && svg.startsWith('<svg') && svg.endsWith('</svg>')
  const problem = xmlProblem(svg)
  const ok = shape && !problem
  if (!ok) bad++
  console.log(`${ok ? 'ok  ' : 'FAIL'} ${f.replace('.ts', '').padEnd(12)} ${String(svg.length).padStart(7)} chars (${Math.round((100 * svg.length) / LIMIT)}% of ${LIMIT})${problem ? `  ${problem}` : ''}`)
}
process.exit(bad ? 1 : 0)
