import { expect, test } from 'claude-code/testing'

const PANE = {
  plugin: 'uit-theme',
  component: 'Pane',
  requestId: 'uit-preview',
  props: {
    title: 'UIT themes',
    isFocused: true,
    bodyColumns: 60,
    placement: 'dock',
    scroll: { offset: 0, bodyRows: 40 },
    view: {},
  },
} as const

test('the pane previews a theme, steps through the list and applies one', async ($, on) => {
  const sets: string[] = []
  on('command.register', (_, e) => ({ value: { command: e.name } }))
  on('store.get', () => ({ value: 'metro' }))
  on('store.set', () => ({ value: undefined }))
  on('theme.set', (_, e) => {
    sets.push(String(e.backdrop?.scene))
    return { value: { isDrawn: true as const, requestId: 'r' } }
  })
  on('ui.toast', () => ({ value: undefined }))
  on('ui.open', () => ({ value: { isPlaced: true } }))
  on('session.start', (_, e) => ({ cwd: e.cwd }))

  await $.session.start({ cwd: '/', surface: 'desktop', isInteractive: true })
  expect(sets).toEqual(['uit-metro'])

  const ui = await $.ui.mount({ ...PANE, surface: 'desktop' })
  expect(await ui.find({ type: 'Svg' })).toBeDefined()
  expect((await ui.find({ key: 'apply' }))?.text).toBe('Applied')
  expect(await ui.find({ type: 'Text', text: 'Metro Dusk' })).toBeDefined()

  await ui.press({ key: 'theme-silicon' })
  expect(await ui.find({ type: 'Text', text: 'Silicon' })).toBeDefined()
  expect((await ui.find({ key: 'apply' }))?.text).toBe('Apply Silicon')

  await ui.press({ key: 'theme-tet' })
  expect((await ui.find({ key: 'apply' }))?.text).toBe('Apply Tet Bloom')
  // No hotkeys anywhere, and no list to scroll.
  expect((await ui.findAll({ type: 'Button' })).length).toBe(32)
  expect((await ui.find({ key: 'themes' }))?.props.flexWrap).toBe('wrap')
  expect((await ui.findAll({ type: 'Button' })).every(b => b.props.hotkey === undefined)).toBe(true)

  await ui.press({ key: 'apply' })
  expect(sets.at(-1)).toBe('uit-tet')
  expect((await ui.find({ key: 'apply' }))?.text).toBe('Applied')
  await ui.unmount()
})

test('the pane draws on every surface, without a scene where there is no Svg', async ($, on) => {
  on('store.get', () => ({ value: 'navy' }))
  for (const surface of ['terminal', 'desktop', 'vscode', 'mobile'] as const) {
    const ui = await $.ui.mount({ ...PANE, surface })
    expect(await ui.find({ type: 'Text', text: 'UIT Navy' })).toBeDefined()
    expect((await ui.find({ type: 'Svg' })) === undefined).toBe(surface === 'terminal')
    await ui.unmount()
  }
})

test('minimized to a widget, the pane shows the scene and its name alone', async ($, on) => {
  on('store.get', () => ({ value: 'navy' }))
  const ui = await $.ui.mount({ ...PANE, props: { ...PANE.props, placement: 'widget' }, surface: 'desktop' })
  expect(await ui.find({ type: 'Svg' })).toBeDefined()
  expect(await ui.find({ key: 'apply' })).toBeUndefined()
  await ui.unmount()
})
