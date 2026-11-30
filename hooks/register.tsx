import { atom, read, update } from 'claude-code'
import type { EngineInterface as Engine, Register, ThemeSetArgs } from 'claude-code'

import { makeColors } from './make-colors.js'
import {
  AFTERSCHOOL,
  ATLANTIS,
  AURORA,
  CONCERT,
  CYBERPUNK,
  DAWN,
  DIBAO,
  DOOMSDAY,
  EXAM,
  GHIBLI,
  GRADUATION,
  HEIST,
  INVADERS,
  JOBFAIR,
  JURASSIC,
  KAIJU,
  MARS,
  METRO,
  MONSOON,
  NAVY,
  NOEL,
  OUTBREAK,
  OVERGROWN,
  PIRATES,
  SILICON,
  TEACHERS,
  TET,
  TRUNGTHU,
  VICE,
  WESTERN,
  WIZARD,
} from './palettes'
import { previewPage } from './preview'
import { SCENE as AFTERSCHOOL_SCENE } from './scenes/afterschool'
import { SCENE as ATLANTIS_SCENE } from './scenes/atlantis'
import { SCENE as AURORA_SCENE } from './scenes/aurora'
import { SCENE as CONCERT_SCENE } from './scenes/concert'
import { SCENE as CYBERPUNK_SCENE } from './scenes/cyberpunk'
import { SCENE as DAWN_SCENE } from './scenes/dawn'
import { SCENE as DIBAO_SCENE } from './scenes/dibao'
import { SCENE as DOOMSDAY_SCENE } from './scenes/doomsday'
import { SCENE as EXAM_SCENE } from './scenes/exam'
import { SCENE as GHIBLI_SCENE } from './scenes/ghibli'
import { SCENE as GRADUATION_SCENE } from './scenes/graduation'
import { SCENE as HEIST_SCENE } from './scenes/heist'
import { SCENE as INVADERS_SCENE } from './scenes/invaders'
import { SCENE as JOBFAIR_SCENE } from './scenes/jobfair'
import { SCENE as JURASSIC_SCENE } from './scenes/jurassic'
import { SCENE as KAIJU_SCENE } from './scenes/kaiju'
import { SCENE as MARS_SCENE } from './scenes/mars'
import { SCENE as METRO_SCENE } from './scenes/metro'
import { SCENE as MONSOON_SCENE } from './scenes/monsoon'
import { SCENE as NAVY_SCENE } from './scenes/navy'
import { SCENE as NOEL_SCENE } from './scenes/noel'
import { SCENE as OUTBREAK_SCENE } from './scenes/outbreak'
import { SCENE as OVERGROWN_SCENE } from './scenes/overgrown'
import { SCENE as PIRATES_SCENE } from './scenes/pirates'
import { SCENE as SILICON_SCENE } from './scenes/silicon'
import { SCENE as TEACHERS_SCENE } from './scenes/teachers'
import { SCENE as TET_SCENE } from './scenes/tet'
import { SCENE as TRUNGTHU_SCENE } from './scenes/trungthu'
import { SCENE as VICE_SCENE } from './scenes/vice'
import { SCENE as WESTERN_SCENE } from './scenes/western'
import { SCENE as WIZARD_SCENE } from './scenes/wizard'

type Palette = Parameters<typeof makeColors>[0]

interface Theme {
  id: string
  title: string
  blurb: string
  palette: Palette
  scheme?: 'light' | 'dark'
  /** The animated scene and the glass over it. */
  scene: { svg: string; alt: string; tint: string; opacity: number }
}

const THEMES: readonly Theme[] = [
  {
    id: 'navy',
    title: 'UIT Navy',
    blurb: 'Pixel campus by the lake at night, UIT constellation, crescent moon',
    palette: NAVY,
    scene: {
      svg: NAVY_SCENE,
      alt: 'A pixel-art university campus at night by a lake, with a UIT constellation and a crescent moon under a starry sky',
      tint: '#04102a',
      opacity: 0.72,
    },
  },
  {
    id: 'monsoon',
    title: 'Monsoon',
    blurb: 'Saigon rainy season: Building A in the rain, lightning, a wet plaza, the campus bus',
    palette: MONSOON,
    scene: {
      svg: MONSOON_SCENE,
      alt: 'A pixel-art campus building on a rainy night, with lightning, street lamps reflected on a wet plaza and people under umbrellas',
      tint: '#061216',
      opacity: 0.74,
    },
  },
  {
    id: 'metro',
    title: 'Metro Dusk',
    blurb: 'Metro Line 1 gliding past at sunset, Hanoi Highway traffic below',
    palette: METRO,
    scene: {
      svg: METRO_SCENE,
      alt: 'A pixel-art sunset with a white and blue metro train crossing an elevated viaduct, a campus tower and highway light trails',
      tint: '#120c22',
      opacity: 0.72,
    },
  },
  {
    id: 'silicon',
    title: 'Silicon',
    blurb: 'The campus as a circuit board: UIT processor, memory, data bus packets',
    palette: SILICON,
    scene: {
      svg: SILICON_SCENE,
      alt: 'A pixel-art circuit board seen from above, with a UIT processor, memory slots, blinking LEDs and packets running along copper traces',
      tint: '#03120e',
      opacity: 0.74,
    },
  },
  {
    id: 'tet',
    title: 'Tet Bloom',
    blurb: 'Lunar New Year on campus: hoa mai, red lanterns, fireworks',
    palette: TET,
    scene: {
      svg: TET_SCENE,
      alt: 'A pixel-art Lunar New Year night on campus, with a blooming yellow apricot tree, red lanterns, a greeting banner and fireworks',
      tint: '#14070c',
      opacity: 0.74,
    },
  },
  {
    id: 'trungthu',
    title: 'Trung Thu',
    blurb: 'Mid-Autumn on campus: full moon, star lanterns, a lion dance, mooncakes',
    palette: TRUNGTHU,
    scene: {
      svg: TRUNGTHU_SCENE,
      alt: 'A pixel-art Mid-Autumn night on campus, with a full moon, star lanterns, children in a lantern parade, a lion dance and mooncakes',
      tint: '#0b0a20',
      opacity: 0.72,
    },
  },
  {
    id: 'exam',
    title: 'Exam Night',
    blurb: 'The library at 2 AM in exam season: desk lamps, rain on the window, a phin of coffee',
    palette: EXAM,
    scene: {
      svg: EXAM_SCENE,
      alt: 'A pixel-art library late at night, with bookshelves, green desk lamps, a wall clock, rain on a tall window and a Vietnamese iced coffee dripping',
      tint: '#100b07',
      opacity: 0.74,
    },
  },
  {
    id: 'dawn',
    title: 'Campus Dawn',
    blurb: 'Sunrise over the lake by the dorms, mist, birds, bikes on the lakeside road (light)',
    palette: DAWN,
    scheme: 'light',
    scene: {
      svg: DAWN_SCENE,
      alt: 'A pixel-art sunrise over a lake, with dormitory blocks, a campus tower, mist on the water, birds and cyclists on a road',
      tint: '#f4efe6',
      opacity: 0.7,
    },
  },
  {
    id: 'jobfair',
    title: 'Job Fair',
    blurb: 'Job fair day: striped tents, a balloon arch, Tower E catching the light',
    palette: JOBFAIR,
    scene: {
      svg: JOBFAIR_SCENE,
      alt: 'A pixel-art job fair on a university campus, with blue and white striped tents, a balloon arch, a crowd of students and a green glass tower',
      tint: '#030c2c',
      opacity: 0.72,
    },
  },
  {
    id: 'afterschool',
    title: 'After School',
    blurb: 'Dusk on the main road: Tower E lights up, students ride home, stars come out',
    palette: AFTERSCHOOL,
    scene: {
      svg: AFTERSCHOOL_SCENE,
      alt: 'A pixel-art campus at dusk, with domed lecture halls, a lit glass tower, street lamps on a wet road and students heading home on motorbikes',
      tint: '#0d0b26',
      opacity: 0.72,
    },
  },
  {
    id: 'graduation',
    title: 'Graduation Day',
    blurb: 'Gowns and lime stoles on the lawn, caps in the air, confetti (light)',
    palette: GRADUATION,
    scheme: 'light',
    scene: {
      svg: GRADUATION_SCENE,
      alt: 'A pixel-art graduation morning, with graduates in dark blue gowns and green stoles tossing caps, families with flowers, domed halls and a glass tower',
      tint: '#eef4fa',
      opacity: 0.7,
    },
  },
  {
    id: 'teachers',
    title: "Teachers' Day",
    blurb: '20/11 in a lecture room: flowers for the lecturer, fairy lights, Tower E outside',
    palette: TEACHERS,
    scene: {
      svg: TEACHERS_SCENE,
      alt: 'A pixel-art lecture room on Vietnamese Teachers\' Day, with students giving flowers to a lecturer in an ao dai, fairy lights, hearts on a whiteboard and a lit tower outside the window',
      tint: '#140a16',
      opacity: 0.74,
    },
  },
  {
    id: 'wizard',
    title: 'School of Wizardry',
    blurb: 'UIT as a castle by the lake: turrets, floating candles, owls, students on broomsticks',
    palette: WIZARD,
    scene: {
      svg: WIZARD_SCENE,
      alt: 'A pixel-art university campus at night as a wizarding castle, with domed halls between turrets, an observatory tower, floating candles, owls, students flying on broomsticks, robed students carrying glowing wand-lights and a full moon reflected in a lake',
      tint: '#0a0a26',
      opacity: 0.72,
    },
  },
  {
    id: 'doomsday',
    title: 'Doomsday Premiere',
    blurb: 'Premiere night under a doomsday portal: a hero on Tower E, searchlights, a red carpet crowd',
    palette: DOOMSDAY,
    scene: {
      svg: DOOMSDAY_SCENE,
      alt: 'A pixel-art stormy night on a university campus, with a swirling green and violet portal in the sky, a beam of light rising from a glass tower where a caped figure stands, searchlights, and a crowd with phones along a red carpet',
      tint: '#030b0c',
      opacity: 0.74,
    },
  },
  {
    id: 'vice',
    title: 'Vice Campus',
    blurb: 'Neon sunset boulevard: a slit sun over the lake, palms, flamingos, sports cars, a helicopter over the Tower E hotel',
    palette: VICE,
    scene: {
      svg: VICE_SCENE,
      alt: 'A pixel-art neon sunset over a lake, with a huge striped sun, leaning palm trees, a pastel art-deco tower with neon strips, a domed beach club, flamingos, sports cars on a boulevard and a helicopter sweeping a searchlight',
      tint: '#160a30',
      opacity: 0.72,
    },
  },
  {
    id: 'cyberpunk',
    title: 'UIT 2077',
    blurb: 'Neon-noir campus in the rain: hologram billboards on Tower E, hover traffic, a night food cart, puddles full of neon',
    palette: CYBERPUNK,
    scene: {
      svg: CYBERPUNK_SCENE,
      alt: 'A pixel-art futuristic campus on a rainy night, with a dark glass tower carrying glowing billboards and antenna lights, domed halls ringed in neon, flying cars with light trails, people under umbrellas, a food cart and neon reflections on a wet road',
      tint: '#0a0618',
      opacity: 0.74,
    },
  },
  {
    id: 'dibao',
    title: 'Di Bao',
    blurb: 'Football-win night at the UIT gate: scooters streaming past with red flags, flares, fireworks',
    palette: DIBAO,
    scene: {
      svg: DIBAO_SCENE,
      alt: 'A pixel-art night street outside a university, with scooters carrying riders in red shirts waving red flags with a gold star, cheering fans on the sidewalk, red flares, fireworks, domed halls and a glass tower hung with a long red banner',
      tint: '#14070e',
      opacity: 0.74,
    },
  },
  {
    id: 'concert',
    title: 'Campus Concert',
    blurb: 'Festival night on the sports field: LED stage, sweeping light beams, a sea of lightsticks',
    palette: CONCERT,
    scene: {
      svg: CONCERT_SCENE,
      alt: 'A pixel-art outdoor concert at night on a university field, with a truss stage and a colourful LED wall, a band, light beams sweeping the sky, a crowd seen from behind holding pink and cyan lightsticks, balloons and a lit glass tower',
      tint: '#0a0518',
      opacity: 0.74,
    },
  },
  {
    id: 'kaiju',
    title: 'Kaiju Night',
    blurb: 'A colossus rises behind the domed halls: glowing plates, searchlights, helicopters, everyone riding out',
    palette: KAIJU,
    scene: {
      svg: KAIJU_SCENE,
      alt: 'A pixel-art stormy night on a university campus, with a giant dark creature with glowing blue back plates rising behind domed halls, searchlights and helicopters in the rain, a lit glass tower and students fleeing on scooters',
      tint: '#040d12',
      opacity: 0.74,
    },
  },
  {
    id: 'invaders',
    title: 'Invaders',
    blurb: 'Pixel aliens march over campus: Tower E fires back, shields over the domes, a saucer overhead',
    palette: INVADERS,
    scene: {
      svg: INVADERS_SCENE,
      alt: 'A pixel-art night sky full of rows of small green, magenta and cyan aliens above a university campus, with a glass tower firing laser bolts from its roof, green shield arcs over domed halls, and students cheering on the street',
      tint: '#04061a',
      opacity: 0.74,
    },
  },
  {
    id: 'mars',
    title: 'Mars Campus',
    blurb: 'The first off-world campus: habitat domes, a rocket on the pad, a rover out past Tower E',
    palette: MARS,
    scene: {
      svg: MARS_SCENE,
      alt: 'A pixel-art university campus on Mars at dusk, with glass habitat domes over domed halls, a rocket on a launch pad, a glass tower with solar panels and a dish, a rover, students in spacesuits and a small blue Earth in a butterscotch sky',
      tint: '#160a0e',
      opacity: 0.73,
    },
  },
  {
    id: 'atlantis',
    title: 'Atlantis',
    blurb: 'The campus under the sea after the biggest king tide ever: kelp, jellyfish, a whale, a yellow submarine',
    palette: ATLANTIS,
    scene: {
      svg: ATLANTIS_SCENE,
      alt: 'A pixel-art university campus under the sea, with coral and kelp growing on domed halls and a glass tower with lit windows, light shafts, jellyfish, schools of fish, a whale, a sea turtle, a scuba diver and a yellow mini-submarine',
      tint: '#04122c',
      opacity: 0.72,
    },
  },
  {
    id: 'aurora',
    title: 'Aurora',
    blurb: 'A solar storm brings the northern lights to the lake: green and violet curtains, shooting stars, fireflies',
    palette: AURORA,
    scene: {
      svg: AURORA_SCENE,
      alt: 'A pixel-art lakeside campus at night under green and violet aurora curtains, with a starry sky, a dark glass tower, a domed hall, the lights mirrored in a lake and students watching from the bank',
      tint: '#030718',
      opacity: 0.72,
    },
  },
  {
    id: 'noel',
    title: 'Snow at UIT',
    blurb: 'The impossible Saigon Christmas: snow on the domes and palms, a lit tree on the plaza, a snowman in a non la',
    palette: NOEL,
    scene: {
      svg: NOEL_SCENE,
      alt: 'A pixel-art university campus on a snowy Christmas night, with snow-capped domed halls and a glass tower, frosted palms, a decorated tree with blinking lights and presents, string lights between lamp posts, a snowman wearing a conical hat and scooters on a slushy road',
      tint: '#06142a',
      opacity: 0.74,
    },
  },
  {
    id: 'jurassic',
    title: 'Jurassic Campus',
    blurb: 'Dinosaurs move onto campus: a sauropod wading in the lake, a raptor on a leash, pterosaurs overhead (light)',
    palette: JURASSIC,
    scheme: 'light',
    scene: {
      svg: JURASSIC_SCENE,
      alt: 'A pixel-art sunny morning on a university campus, with a long-necked dinosaur wading in a lake beside palms, a small horned dinosaur grazing by a domed hall, a student walking a little raptor on a leash, pterosaurs in the sky and a glass tower with vines',
      tint: '#eaf0dc',
      opacity: 0.7,
    },
  },
  {
    id: 'overgrown',
    title: 'Overgrown',
    blurb: 'Twenty years after everyone left: vines on Tower E, deer on the main road, a stream from the lake (light)',
    palette: OVERGROWN,
    scheme: 'light',
    scene: {
      svg: OVERGROWN_SCENE,
      alt: 'A pixel-art abandoned campus reclaimed by nature on a bright morning, with a vine-covered glass tower, mossy domed halls, a rusted bus, grazing deer, a stream with a small waterfall and a traveller walking with a dog',
      tint: '#e6ead6',
      opacity: 0.7,
    },
  },
  {
    id: 'ghibli',
    title: 'Spirit Campus',
    blurb: 'A summer afternoon with a forest spirit dozing under the flame tree and a fox-bus at the stop (light)',
    palette: GHIBLI,
    scheme: 'light',
    scene: {
      svg: GHIBLI_SCENE,
      alt: 'A pixel-art summer afternoon on a university campus, with towering clouds, a big round green forest spirit dozing under a red flame tree, a fox-shaped bus at a bus stop, a domed hall and a glass tower covered in ivy',
      tint: '#e8f0e2',
      opacity: 0.7,
    },
  },
  {
    id: 'western',
    title: 'Wild West UIT',
    blurb: 'High noon on the main road: saloon-front halls, a windmill on Tower E, a horse hitched beside a scooter (light)',
    palette: WESTERN,
    scheme: 'light',
    scene: {
      svg: WESTERN_SCENE,
      alt: 'A pixel-art frontier town at noon on a university campus, with domed halls behind wooden saloon fronts, a glass tower topped with a water tank and a windmill, mesas, cacti, a horse hitched beside a scooter and people in hats on a sandy street',
      tint: '#f0e4cc',
      opacity: 0.7,
    },
  },
  {
    id: 'heist',
    title: 'Exam Heist',
    blurb: '3 AM at Tower E: red jumpsuits on ropes, laser tripwires on the plaza, a getaway van',
    palette: HEIST,
    scene: {
      svg: HEIST_SCENE,
      alt: 'A pixel-art night on a university campus under a full moon, with figures in red jumpsuits rappelling down a glass tower, red laser tripwires across a plaza, a guard with a flashlight and a van waiting on the road',
      tint: '#050818',
      opacity: 0.74,
    },
  },
  {
    id: 'pirates',
    title: 'Pirates of Thu Duc',
    blurb: 'A galleon anchored on the lake at dusk, a treasure chest on the bank, Tower E as the lighthouse',
    palette: PIRATES,
    scene: {
      svg: PIRATES_SCENE,
      alt: 'A pixel-art dusk over a campus lake, with a three-masted pirate ship at anchor, a rowboat, pirates around a glowing treasure chest on the shore, palms, a domed hall and a glass tower with a lighthouse beam',
      tint: '#0e0a26',
      opacity: 0.72,
    },
  },
  {
    id: 'outbreak',
    title: 'Outbreak',
    blurb: 'A quarantined campus on a foggy night: the lab tower glows green, survivors hold the barricade',
    palette: OUTBREAK,
    scene: {
      svg: OUTBREAK_SCENE,
      alt: 'A pixel-art foggy night on a quarantined university campus, with boarded domed halls, a glass tower lit toxic green under a red beacon, a sandbag barricade with two survivors and a quarantine tent, an abandoned police car, zombies shambling and a helicopter searchlight',
      tint: '#060d0d',
      opacity: 0.74,
    },
  },
]

const ALIASES: Record<string, string> = { scene: 'navy', 'tet-bloom': 'tet', 'metro-dusk': 'metro', 'trung-thu': 'trungthu', 'mid-autumn': 'trungthu', 'exam-night': 'exam', 'campus-dawn': 'dawn', 'job-fair': 'jobfair', 'after-school': 'afterschool', dusk: 'afterschool', grad: 'graduation', 'teachers-day': 'teachers', '20-11': 'teachers', '2011': 'teachers', hogwarts: 'wizard', wizardry: 'wizard', avengers: 'doomsday', premiere: 'doomsday', gta: 'vice', 'vice-city': 'vice', '2077': 'cyberpunk', 'di-bao': 'dibao', bao: 'dibao', festival: 'concert', godzilla: 'kaiju', arcade: 'invaders', atlantic: 'atlantis', sea: 'atlantis', snow: 'noel', christmas: 'noel', xmas: 'noel', dino: 'jurassic', dinosaurs: 'jurassic', 'northern-lights': 'aurora', spirit: 'ghibli', 'wild-west': 'western', cowboy: 'western', 'exam-heist': 'heist', pirate: 'pirates', zombie: 'outbreak', zombies: 'outbreak', 're': 'outbreak' }
const STORE_KEY = 'theme'
const LEGACY_KEY = 'variant'
const PLUGIN = 'uit-theme'
const sceneName = (theme: Theme) => `uit-${theme.id}`

const COLORS = new Map(THEMES.map(theme => [theme.id, makeColors(theme.palette)]))

const findTheme = (word: string) => THEMES.find(theme => theme.id === (ALIASES[word] ?? word))

const lookFor = (theme: Theme): ThemeSetArgs => {
  const base = { colors: COLORS.get(theme.id)!.theme, overrideColorScheme: theme.scheme ?? 'dark' } as const

  return {
    ...base,
    backdrop: { scene: sceneName(theme), glass: { blur: 14, tint: theme.scene.tint, opacity: theme.scene.opacity } },
  }
}

// The campus scenes come first in THEMES, the crossovers from wizard on.
const FIRST_CROSSOVER = THEMES.findIndex(theme => theme.id === 'wizard')
const groupOf = (theme: Theme) => (THEMES.indexOf(theme) < FIRST_CROSSOVER ? 'Campus' : 'Crossovers')

// The in-app preview pane: the theme it shows, and the theme applied, so an apply from the
// pane or from /uit redraws it.
const PANE = 'uit-preview'
const picked = atom({ plugin: 'uit-theme', key: 'pick' } as const, 'navy')
const applied = atom({ plugin: 'uit-theme', key: 'applied' } as const, 'navy')

const listing = (current: string) =>
  THEMES.map(theme => `${theme.id === current ? '>' : ' '} ${theme.id.padEnd(12)} ${theme.title}: ${theme.blurb}`).join('\n')

const USAGE = [
  `/uit <theme>       switch theme (${THEMES.map(theme => theme.id).join(', ')})`,
  '/uit next          cycle to the next theme',
  '/uit list          list themes',
  '/uit off           back to the default look',
  '/uit-preview       preview and apply themes in a pane beside the chat',
  '/uit-preview web   open the browser gallery of every scene',
  '/uit-preview stop  stop the browser gallery server',
].join('\n')

// ---------------------------------------------------------------- preview server
// A python http.server on 127.0.0.1 serving a temp folder of the scenes. It lives as long
// as its stream loop: stopping it, or the module unloading, ends the child.
let server: { url: string; dir: string; stop: () => void } | undefined

async function startPreview($: Engine, current: string): Promise<string> {
  if (server) {
    return server.url
  }

  const made = await $.process.run(['python3', '-c', 'import tempfile;print(tempfile.mkdtemp(prefix="uit-preview-"))'])
  if (made.exitCode !== 0) {
    throw new Error(`python3 is needed for the preview server: ${made.stderr.trim() || 'it did not run'}`)
  }
  const dir = made.stdout.trim()

  for (const theme of THEMES) {
    await $.fs.write(`${dir}/${theme.id}.svg`, theme.scene.svg)
  }
  await $.fs.write(
    `${dir}/index.html`,
    previewPage({
      current,
      themes: THEMES.map(theme => ({
        id: theme.id,
        title: theme.title,
        blurb: theme.blurb,
        group: groupOf(theme),
        anchors: (theme.palette.dark ?? theme.palette.light)!.gray!.anchors as Record<string, string>,
        roles: theme.palette.roles as Record<string, string>,
        tint: theme.scene.tint,
        opacity: theme.scene.opacity,
      })),
    }),
  )

  const stream = $.process.spawn({ argv: ['python3', '-u', '-m', 'http.server', '0', '--bind', '127.0.0.1', '--directory', dir] })

  const url = await new Promise<string>((resolve, reject) => {
    let said = ''
    let settled = false
    void (async () => {
      try {
        for await (const piece of stream) {
          if (settled) {
            continue
          }
          said += piece.text
          const port = /port (\d+)/.exec(said)?.[1]
          if (port) {
            settled = true
            resolve(`http://127.0.0.1:${port}/`)
          }
        }
        if (!settled) {
          reject(new Error(`the preview server stopped before it started: ${said.trim().slice(-300)}`))
        }
      } catch (error) {
        if (!settled) {
          reject(error instanceof Error ? error : new Error(String(error)))
        }
      } finally {
        if (server?.dir === dir) {
          server = undefined
        }
      }
    })()
  })

  server = { url, dir, stop: () => void stream.return(undefined as never) }

  return url
}

// ---------------------------------------------------------------- hooks
export const register: Register = on => {
  on('session.start', async ($, e, next) => {
    for (const theme of THEMES) {
      const unpainted = COLORS.get(theme.id)!.problems.find(line => line.startsWith("Desktop won't paint"))
      if (unpainted !== undefined) {
        $.ui.toast(`${theme.title}: ${unpainted}`)
      }
    }

    await $.command.register({ name: 'uit', description: `UIT themes: /uit <${THEMES.map(theme => theme.id).join('|')}>, next, list, off` })
    await $.command.register({ name: 'uit-preview', description: 'Preview and apply UIT themes in a pane (web: browser gallery, stop: end it)' })

    const current = await currentId($)
    await update($, applied, () => current)
    if (current !== 'off') {
      await update($, picked, () => current)
      await $.theme.set(lookFor(findTheme(current) ?? THEMES[0]!))
    }

    return next(e)
  })

  on('command.run', { command: 'uit' }, async ($, e) => {
    const arg = e.args.trim().toLowerCase()
    const current = await currentId($)

    if (arg === '' || arg === 'list' || arg === 'help') {
      const state = current === 'off' ? 'UIT themes are off.' : `UIT theme: ${current}.`
      return { text: `${state}\n\n${listing(current)}\n\n${USAGE}` }
    }

    if (arg === 'off') {
      await $.store.set(STORE_KEY, 'off')
      await $.theme.clear()
      await update($, applied, () => 'off')
      return { text: 'UIT themes are off. /uit navy turns them back on.' }
    }

    if (arg === 'preview' || arg === 'preview stop') {
      return previewCommand($, arg === 'preview' ? '' : 'stop', current)
    }

    let theme = findTheme(arg)
    if (arg === 'next') {
      const at = THEMES.findIndex(t => t.id === current)
      theme = THEMES[(at + 1) % THEMES.length]
    }
    if (!theme) {
      return { text: `Unknown theme "${arg}".\n\n${listing(current)}\n\n${USAGE}` }
    }

    const set = await applyTheme($, theme)

    return {
      text: set.isDrawn
        ? `UIT theme: ${theme.title}. ${theme.blurb}.`
        : `UIT theme ${theme.title} saved, but nothing draws it here: ${set.reason}`,
    }
  })

  on('command.run', { command: 'uit-preview' }, async ($, e) => previewCommand($, e.args.trim().toLowerCase(), await currentId($)))

  on('ui.render', { component: 'Backdrop' }, ($, e, next) => {
    if (e.surface !== 'desktop' && e.surface !== 'mobile') {
      return next(e)
    }
    const theme = e.props.plugin === PLUGIN ? THEMES.find(t => sceneName(t) === e.props.scene) : undefined
    if (!theme) {
      return next(e)
    }

    const { Svg } = $.ui.resolve(e)

    return <Svg source={theme.scene.svg} alt={theme.scene.alt} isInteractive />
  })

  on('ui.render', { component: 'Pane', requestId: PANE }, async ($, e) => {
    const elements = $.ui.resolve(e)
    const { Box, Text, Button, Select } = elements
    const Svg = 'Svg' in elements ? elements.Svg : undefined
    const theme = findTheme(await read($, picked)) ?? THEMES[0]!
    const current = await read($, applied)
    const isApplied = theme.id === current
    const anchors = (theme.palette.dark ?? theme.palette.light)!.gray!.anchors as Record<string, string>
    const roles = theme.palette.roles as Record<string, string>
    const at = THEMES.indexOf(theme)
    const pick = (id: string) => update($, picked, () => id)
    const step = (by: number) => pick(THEMES[(at + by + THEMES.length) % THEMES.length]!.id)
    const apply = async () => {
      const set = await applyTheme($, theme)
      $.ui.toast(set.isDrawn ? `UIT theme: ${theme.title}` : `UIT theme ${theme.title} saved, but nothing draws it here: ${set.reason}`)
    }

    const scene = Svg ? <Svg source={theme.scene.svg} alt={theme.scene.alt} /> : undefined
    const swatches = (
      <Text>
        {[anchors['surface-0'], anchors['surface-3'], anchors['text-primary'], roles.accent, roles.success, roles.warning, roles.danger, roles.pro].map(color => (
          <Text color={color}>{'■ '}</Text>
        ))}
      </Text>
    )

    // Minimized to a widget: a glance, since clicks may not reach it.
    if (e.props.placement === 'widget') {
      return (
        <Box flexDirection="column" gap="xs">
          {scene}
          <Text weight="semibold" wrap="truncate">{theme.title}</Text>
        </Box>
      )
    }

    const row = (t: Theme) => (
      <Button key={`theme-${t.id}`} plain dimColor={t.id !== theme.id} onPress={() => pick(t.id)}>
        {t.id === theme.id ? '▸ ' : '  '}
        {t.title}
        {t.id === current ? <Text color="claude"> applied</Text> : ''}
      </Button>
    )

    return (
      <Box flexDirection="column" gap="sm">
        {scene}
        <Box flexDirection="row" alignItems="center" gap="sm">
          <Button key="prev" label="Previous" hotkey="k" onPress={() => step(-1)} />
          <Select key="pick" value={theme.id} options={THEMES.map(t => ({ value: t.id, label: t.title }))} onSelect={value => pick(value)} />
          <Button key="next" label="Next" hotkey="j" onPress={() => step(1)} />
        </Box>
        <Box flexDirection="column">
          <Text weight="semibold" size="heading">{theme.title}</Text>
          <Text dimColor>{theme.blurb}</Text>
          {swatches}
        </Box>
        <Box flexDirection="row" alignItems="center" gap="sm">
          <Button key="apply" variant="primary" hotkey="a" label={isApplied ? 'Applied' : `Apply ${theme.title}`} onPress={apply} />
          <Text dimColor mono>/uit {theme.id}</Text>
        </Box>
        {(['Campus', 'Crossovers'] as const).map(group => (
          <Box flexDirection="column" key={`group-${group}`}>
            <Text dimColor weight="semibold">{group}</Text>
            {THEMES.filter(t => groupOf(t) === group).map(row)}
          </Box>
        ))}
      </Box>
    )
  })
}

async function applyTheme($: Engine, theme: Theme) {
  await $.store.set(STORE_KEY, theme.id)
  await update($, applied, () => theme.id)
  await update($, picked, () => theme.id)

  return $.theme.set(lookFor(theme))
}

async function currentId($: Engine): Promise<string> {
  const stored = await $.store.get(STORE_KEY)
  if (stored === 'off' || (typeof stored === 'string' && findTheme(stored))) {
    return stored === 'off' ? 'off' : findTheme(stored)!.id
  }
  // Earlier versions kept scene | still | plain | off under 'variant'; still and plain are gone and fall back to navy.
  const legacy = await $.store.get(LEGACY_KEY)
  if (legacy === 'off') {
    return 'off'
  }

  return typeof legacy === 'string' && findTheme(legacy) ? findTheme(legacy)!.id : 'navy'
}

async function previewCommand($: Engine, arg: string, current: string) {
  if (arg === '' || arg === 'pane') {
    if (current !== 'off') {
      await update($, picked, () => current)
    }
    const opened = await $.ui.open({ id: PANE, title: 'UIT themes', focus: true })
    if (opened.isPlaced || arg === 'pane') {
      return { text: opened.isPlaced ? 'UIT preview pane opened.' : `The UIT preview pane waits: ${opened.reason}` }
    }
    // No surface seats the pane here (a headless run, a narrow terminal): fall back to the browser.
    arg = 'web'
  }

  if (arg !== 'web' && arg !== 'stop') {
    return { text: `Unknown option "${arg}".\n\n${USAGE}` }
  }

  if (arg === 'stop') {
    if (!server) {
      return { text: 'No UIT preview server is running.' }
    }
    const { url } = server
    server.stop()
    server = undefined
    return { text: `Stopped the UIT preview server at ${url}` }
  }

  try {
    const wasRunning = server !== undefined
    const url = await startPreview($, current)
    // Open it in the default browser on macOS; elsewhere the link is enough.
    await $.process.run(['open', url]).catch(() => undefined)
    return {
      text: `${wasRunning ? 'UIT preview is already running' : 'UIT preview is up'}: ${url}\nLeft and right arrow keys switch scenes, G toggles the chat glass. /uit-preview stop ends it.`,
    }
  } catch (error) {
    return { text: `Could not start the UIT preview: ${error instanceof Error ? error.message : String(error)}` }
  }
}
