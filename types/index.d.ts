// The values uit-theme keeps in $.state for its preview pane: the theme the pane shows
// (pick) and the theme applied, or 'off' (applied).
export type ThemeId = string

declare module 'claude-code' {
  interface PluginState {
    'uit-theme': { pick: ThemeId; applied: ThemeId }
  }
}
