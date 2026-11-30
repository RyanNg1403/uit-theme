// One dark palette per theme. Each feeds makeColors; surfaces sit under the scene's glass.
const palette = (
  label: string,
  id: string,
  roles: { accent: string; danger: string; success: string; warning: string; pro: string },
  surfaces: readonly [string, string, string, string],
  text: readonly [string, string, string],
  git: { added: string; removed: string; modified: string; merged: string },
) =>
  ({
    label,
    id,
    only: 'dark',
    roles,
    dark: {
      gray: {
        anchors: {
          'surface-0': surfaces[0],
          'surface-1': surfaces[1],
          'surface-2': surfaces[2],
          'surface-3': surfaces[3],
          'text-primary': text[0],
          'text-secondary': text[1],
          'text-muted': text[2],
        },
      },
      git,
    },
  }) as const

// VNU navy surfaces, the UIT logo blue as accent.
export const NAVY = palette(
  'UIT Navy',
  'uit-navy',
  { accent: '#3f78e0', danger: '#ee583a', success: '#26a146', warning: '#f6c445', pro: '#8a72e8' },
  ['#04102a', '#081734', '#0c1d3e', '#112447'],
  ['#eaf0fb', '#c3cfe6', '#94a6c8'],
  { added: '#52cf74', removed: '#f07a5f', modified: '#f6c445', merged: '#b3a3f7' },
)

// Rain-dark teal, with the wet glass of Building A.
export const MONSOON = palette(
  'UIT Monsoon',
  'uit-monsoon',
  { accent: '#2fb5a8', danger: '#f47c6a', success: '#4fcc7a', warning: '#f2c46a', pro: '#a898f4' },
  ['#061216', '#0a191e', '#0e2127', '#122930'],
  ['#e3f1f2', '#bcd3d6', '#8aa6ab'],
  { added: '#5ad08a', removed: '#f07a6a', modified: '#f2c46a', merged: '#b0a2f5' },
)

// Dusk violet over Metro Line 1, the sunset as accent.
export const METRO = palette(
  'UIT Metro Dusk',
  'uit-metro',
  { accent: '#e8743a', danger: '#ef4f6a', success: '#4cc38a', warning: '#f6c445', pro: '#b18cf2' },
  ['#120c22', '#181030', '#1f153a', '#271b45'],
  ['#f3ecfb', '#d2c6e6', '#a596c2'],
  { added: '#5fd39a', removed: '#f2708a', modified: '#f6c445', merged: '#c4a6f6' },
)

// Solder-mask green with copper and gold.
export const SILICON = palette(
  'UIT Silicon',
  'uit-silicon',
  { accent: '#30c4b0', danger: '#ef5d4a', success: '#52c96a', warning: '#e8b84a', pro: '#9b86f2' },
  ['#03120e', '#061a14', '#0a221a', '#0f2b21'],
  ['#e2f5ec', '#b9d8ca', '#86a999'],
  { added: '#62d47a', removed: '#f07a68', modified: '#e8b84a', merged: '#b2a2f4' },
)

// Lunar New Year wine red with hoa mai gold.
export const TET = palette(
  'UIT Tet Bloom',
  'uit-tet',
  { accent: '#e85a3a', danger: '#f04a6a', success: '#4cc36a', warning: '#f2b630', pro: '#c08af0' },
  ['#14070c', '#1c0a12', '#250e18', '#2e121f'],
  ['#fbeee8', '#e3cfc8', '#b99d97'],
  { added: '#62d07e', removed: '#f4708a', modified: '#f2b630', merged: '#d0a6f4' },
)

// Mid-Autumn night: moonlit indigo, lantern gold as accent.
export const TRUNGTHU = palette(
  'UIT Trung Thu',
  'uit-trungthu',
  { accent: '#f0a030', danger: '#ef4f5a', success: '#4cc38a', warning: '#f6c445', pro: '#a88cf2' },
  ['#0b0a20', '#100e29', '#151231', '#1a163a'],
  ['#f1eefb', '#cdc8e6', '#9d97c2'],
  { added: '#5fd39a', removed: '#f2708a', modified: '#f6c445', merged: '#c0a6f6' },
)

// Library after midnight: walnut browns under desk-lamp amber.
export const EXAM = palette(
  'UIT Exam Night',
  'uit-exam',
  { accent: '#e8a43a', danger: '#ef6450', success: '#4fbf7a', warning: '#f2c94c', pro: '#a890f0' },
  ['#100b07', '#16100a', '#1d150e', '#241a12'],
  ['#f6efe4', '#d8cbb8', '#a8998a'],
  { added: '#62d07e', removed: '#f07a68', modified: '#f2c94c', merged: '#b8a2f4' },
)

// The one light palette: sunrise cream with UIT blue.
export const DAWN = {
  label: 'UIT Campus Dawn',
  id: 'uit-dawn',
  only: 'light',
  roles: { accent: '#2f63c8', danger: '#c8402e', success: '#2f8a4e', warning: '#b07a12', pro: '#6d4fb0' },
  light: {
    gray: {
      anchors: {
        'surface-0': '#ece6dc',
        'surface-1': '#f3eee6',
        'surface-2': '#faf7f1',
        'surface-3': '#faf7f1',
        'text-primary': '#1d2433',
        'text-secondary': '#3c4657',
        'text-muted': '#545e70',
      },
    },
    git: { added: '#2d8a4e', removed: '#c0392b', modified: '#a86f14', merged: '#6d4f94' },
  },
} as const

// Job fair day: deep cobalt under the blue-and-white tents.
export const JOBFAIR = palette(
  'UIT Job Fair',
  'uit-jobfair',
  { accent: '#4a8cff', danger: '#ef5d5a', success: '#4cc37a', warning: '#f2c44a', pro: '#9a86f2' },
  ['#030c2c', '#061338', '#0a1a44', '#0f2150'],
  ['#eaf0fb', '#c3cfe6', '#94a6c8'],
  { added: '#5ad08a', removed: '#f07a6a', modified: '#f2c44a', merged: '#b3a3f7' },
)

// After school: dusk indigo, the sunset as accent.
export const AFTERSCHOOL = palette(
  'UIT After School',
  'uit-afterschool',
  { accent: '#ec8466', danger: '#ef4f6a', success: '#4cc38a', warning: '#f2c45a', pro: '#a98cf2' },
  ['#0d0b26', '#130f31', '#19143b', '#201946'],
  ['#f1eefb', '#cfc9e8', '#a09ac4'],
  { added: '#5fd39a', removed: '#f2708a', modified: '#f2c45a', merged: '#c0a6f6' },
)

// Teachers' Day: plum evening, rose as accent.
export const TEACHERS = palette(
  "UIT Teachers' Day",
  'uit-teachers',
  { accent: '#ec6a86', danger: '#f0505a', success: '#4cc37a', warning: '#f2be4a', pro: '#b58af0' },
  ['#140a16', '#1c0e1f', '#241228', '#2d1732'],
  ['#fbeef3', '#e2cdd8', '#b89aab'],
  { added: '#62d07e', removed: '#f4708a', modified: '#f2be4a', merged: '#d0a6f4' },
)

// Graduation day, light: morning sky with the gown navy as accent.
export const GRADUATION = {
  label: 'UIT Graduation Day',
  id: 'uit-graduation',
  only: 'light',
  roles: { accent: '#2c4196', danger: '#c8402e', success: '#2f7a2a', warning: '#a8700f', pro: '#6d4fb0' },
  light: {
    gray: {
      anchors: {
        'surface-0': '#e4ecf4',
        'surface-1': '#edf2f8',
        'surface-2': '#f8fafd',
        'surface-3': '#f8fafd',
        'text-primary': '#16213a',
        'text-secondary': '#34405a',
        'text-muted': '#4f5a72',
      },
    },
    git: { added: '#2d7a3e', removed: '#c0392b', modified: '#a86f14', merged: '#6d4f94' },
  },
} as const

// ---------------------------------------------------------------- crossover themes

const lightPalette = (
  label: string,
  id: string,
  roles: { accent: string; danger: string; success: string; warning: string; pro: string },
  surfaces: readonly [string, string, string, string],
  text: readonly [string, string, string],
  git: { added: string; removed: string; modified: string; merged: string },
) =>
  ({
    label,
    id,
    only: 'light',
    roles,
    light: {
      gray: {
        anchors: {
          'surface-0': surfaces[0],
          'surface-1': surfaces[1],
          'surface-2': surfaces[2],
          'surface-3': surfaces[3],
          'text-primary': text[0],
          'text-secondary': text[1],
          'text-muted': text[2],
        },
      },
      git,
    },
  }) as const

// Castle indigo under candle gold.
export const WIZARD = palette(
  'UIT School of Wizardry',
  'uit-wizard',
  { accent: '#e8b040', danger: '#ef5a5a', success: '#4cc38a', warning: '#f6c445', pro: '#a88cf2' },
  ['#0a0a26', '#0f0f31', '#15143c', '#1b1a47'],
  ['#f2eefb', '#cec8e8', '#9e98c6'],
  { added: '#5fd39a', removed: '#f2707a', modified: '#f6c445', merged: '#c0a6f6' },
)

// Snow night: cold blue with ribbon red.
export const NOEL = palette(
  'UIT Snow',
  'uit-noel',
  { accent: '#e8504a', danger: '#f0506a', success: '#3fbf7a', warning: '#f2c44a', pro: '#9a8cf2' },
  ['#06142a', '#0a1c36', '#0e2442', '#132c4e'],
  ['#eaf3fc', '#c2d3e8', '#90a8c6'],
  { added: '#5ad08a', removed: '#f07a7a', modified: '#f2c44a', merged: '#b3a3f7' },
)

// Storm black-green, the portal's green as accent.
export const DOOMSDAY = palette(
  'UIT Doomsday Premiere',
  'uit-doomsday',
  { accent: '#35d488', danger: '#e23a48', success: '#58d08a', warning: '#f2c45a', pro: '#b07af6' },
  ['#030b0c', '#06181a', '#0a2022', '#0f292b'],
  ['#e4f5ec', '#bcd8cb', '#88a99b'],
  { added: '#5ad08a', removed: '#f4707a', modified: '#f2c45a', merged: '#c0a2f6' },
)

// Arcade cabinet navy with phosphor cyan.
export const INVADERS = palette(
  'UIT Invaders',
  'uit-invaders',
  { accent: '#4fd0f0', danger: '#ff4a6a', success: '#4fd87a', warning: '#ffc23a', pro: '#e060d0' },
  ['#04061a', '#080b26', '#0c1032', '#11163f'],
  ['#eaf0ff', '#c2c8ea', '#9298c6'],
  { added: '#5ce08a', removed: '#ff7090', modified: '#ffc23a', merged: '#d08af6' },
)

// Football-win night: maroon street, flag red.
export const DIBAO = palette(
  'UIT Di Bao',
  'uit-dibao',
  { accent: '#e8413a', danger: '#f04a6a', success: '#4cc36a', warning: '#ffd04a', pro: '#c08af0' },
  ['#14070e', '#1c0a14', '#250e1b', '#2e1222'],
  ['#fbeee8', '#e3cfc8', '#b99d97'],
  { added: '#62d07e', removed: '#f4708a', modified: '#ffd04a', merged: '#d0a6f4' },
)

// Festival night: violet-black with stage magenta.
export const CONCERT = palette(
  'UIT Campus Concert',
  'uit-concert',
  { accent: '#ff3aa8', danger: '#f0505a', success: '#4cc38a', warning: '#ffb84a', pro: '#a88cf2' },
  ['#0a0518', '#100822', '#170c2d', '#1e1138'],
  ['#f4eefb', '#d3c8e8', '#a497c4'],
  { added: '#5fd39a', removed: '#f2708a', modified: '#ffb84a', merged: '#c0a6f6' },
)

// Storm teal-black with the creature's glow.
export const KAIJU = palette(
  'UIT Kaiju Night',
  'uit-kaiju',
  { accent: '#2fc4e8', danger: '#f2584a', success: '#4cc38a', warning: '#f2c45a', pro: '#9a8cf2' },
  ['#040d12', '#07151c', '#0b1d26', '#102630'],
  ['#e2f3f6', '#b9d3d9', '#86a6ae'],
  { added: '#5ad08a', removed: '#f07a6a', modified: '#f2c45a', merged: '#b0a2f5' },
)

// Light: fern green on sky cream.
export const JURASSIC = lightPalette(
  'UIT Jurassic Campus',
  'uit-jurassic',
  { accent: '#2f7a3a', danger: '#c8402e', success: '#2f8a4e', warning: '#a8700f', pro: '#6d4fb0' },
  ['#eaf0dc', '#f1f5e6', '#f9fbf2', '#f9fbf2'],
  ['#1c2a1e', '#384a3a', '#526354'],
  { added: '#2d8a4e', removed: '#c0392b', modified: '#a86f14', merged: '#6d4f94' },
)

// Martian dusk: maroon-black with a cool cyan.
export const MARS = palette(
  'UIT Mars Campus',
  'uit-mars',
  { accent: '#3ac8e0', danger: '#f0604a', success: '#5ad08a', warning: '#f2b84a', pro: '#b08af0' },
  ['#160a0e', '#1e0e13', '#271319', '#30181f'],
  ['#fbeee6', '#e2cdc0', '#b89a8c'],
  { added: '#62d08a', removed: '#f47a68', modified: '#f2b84a', merged: '#c0a6f6' },
)

// Abyss navy with coral pink.
export const ATLANTIS = palette(
  'UIT Atlantis',
  'uit-atlantis',
  { accent: '#f0788a', danger: '#f4605a', success: '#4ad0a0', warning: '#f2c44a', pro: '#a898f4' },
  ['#04122c', '#071a38', '#0a2244', '#0e2a50'],
  ['#e4f6f8', '#bcd8de', '#88aab6'],
  { added: '#5ad8a0', removed: '#f47a80', modified: '#f2c44a', merged: '#b0a2f5' },
)

// Neon sunset: boulevard purple with hot pink.
export const VICE = palette(
  'UIT Vice Campus',
  'uit-vice',
  { accent: '#ff4aa8', danger: '#ff5a5a', success: '#3ad8a8', warning: '#ffc04a', pro: '#b48af4' },
  ['#160a30', '#1e0e3e', '#27134c', '#30185a'],
  ['#fbeefa', '#e0c8e6', '#b094c2'],
  { added: '#4ae0b8', removed: '#ff7a8a', modified: '#ffc04a', merged: '#c8a2f8' },
)

// Neon-noir violet-black with acid yellow.
export const CYBERPUNK = palette(
  'UIT 2077',
  'uit-cyberpunk',
  { accent: '#e8e230', danger: '#ff4a6a', success: '#3ae0a0', warning: '#ffb02a', pro: '#c06af8' },
  ['#0a0618', '#100a24', '#170f30', '#1e143c'],
  ['#f0ecfb', '#cbc4e6', '#9a90c0'],
  { added: '#4ae8b0', removed: '#ff6a8a', modified: '#e8e230', merged: '#d08af8' },
)

// Solar-storm night: black-navy with aurora green.
export const AURORA = palette(
  'UIT Aurora',
  'uit-aurora',
  { accent: '#34d68a', danger: '#f0606a', success: '#5ad08a', warning: '#f2c45a', pro: '#a080f0' },
  ['#030718', '#071026', '#0b1732', '#101f3f'],
  ['#e6f4f0', '#bcd2d6', '#8aa4b0'],
  { added: '#5ad08a', removed: '#f2708a', modified: '#f2c45a', merged: '#b8a2f6' },
)

// Light: lichen cream and moss, rust as accent.
export const OVERGROWN = lightPalette(
  'UIT Overgrown',
  'uit-overgrown',
  { accent: '#b8562a', danger: '#c8402e', success: '#2f7a3a', warning: '#a8700f', pro: '#6d4fb0' },
  ['#e6ead6', '#eef1e2', '#f8f9f0', '#f8f9f0'],
  ['#1c2a1e', '#36463a', '#4e5e52'],
  { added: '#2d7a3e', removed: '#c0392b', modified: '#a86f14', merged: '#6d4f94' },
)

// Light: summer-film sky cream with meadow green.
export const GHIBLI = lightPalette(
  'UIT Spirit Campus',
  'uit-ghibli',
  { accent: '#2f6fb8', danger: '#c8402e', success: '#2f8a4e', warning: '#a8700f', pro: '#6d4fb0' },
  ['#e8f0e2', '#f0f5ea', '#f9fbf5', '#f9fbf5'],
  ['#1c2a22', '#38483e', '#526258'],
  { added: '#2d8a4e', removed: '#c0392b', modified: '#a86f14', merged: '#6d4f94' },
)

// Light: high-noon sand with a turquoise accent.
export const WESTERN = lightPalette(
  'UIT Wild West',
  'uit-western',
  { accent: '#1f7f86', danger: '#c8402e', success: '#3a7a2a', warning: '#a8640f', pro: '#7a4fa8' },
  ['#f0e4cc', '#f5ecda', '#fbf6ea', '#fbf6ea'],
  ['#2a2016', '#4a3a2a', '#655443'],
  { added: '#3a7a2e', removed: '#c0392b', modified: '#a86414', merged: '#6d4f94' },
)

// Midnight blue-black with jumpsuit red.
export const HEIST = palette(
  'UIT Exam Heist',
  'uit-heist',
  { accent: '#e8453a', danger: '#f0506a', success: '#4cc38a', warning: '#f2c44a', pro: '#a08cf2' },
  ['#050818', '#090d24', '#0d1330', '#12193c'],
  ['#eaeefb', '#c4cae6', '#949cc4'],
  { added: '#5ad08a', removed: '#f4708a', modified: '#f2c44a', merged: '#b8a6f6' },
)

// Dusk sea indigo with lantern amber.
export const PIRATES = palette(
  'UIT Pirates of Thu Duc',
  'uit-pirates',
  { accent: '#f0a03a', danger: '#ef5a5a', success: '#4cc38a', warning: '#f6c445', pro: '#b08cf2' },
  ['#0e0a26', '#140f31', '#1a143c', '#211a48'],
  ['#f4eefb', '#d2c8e6', '#a297c4'],
  { added: '#5fd39a', removed: '#f2707a', modified: '#f6c445', merged: '#c0a6f6' },
)

// Quarantine night: fog teal-black with biohazard green.
export const OUTBREAK = palette(
  'UIT Outbreak',
  'uit-outbreak',
  { accent: '#6fe07c', danger: '#f04a3a', success: '#58c97a', warning: '#e8c020', pro: '#a898f4' },
  ['#060d0d', '#0a1614', '#0f1f1b', '#142823'],
  ['#e2efe4', '#b9d3c2', '#88a694'],
  { added: '#5ad08a', removed: '#f47a6a', modified: '#e8c020', merged: '#b0a2f5' },
)
