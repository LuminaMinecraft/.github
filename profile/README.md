<p align="center">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/LuminaMinecraft/.github/main/assets/lumina.png">
    <img width="896" src="https://raw.githubusercontent.com/LuminaMinecraft/.github/main/assets/lumina.gif" alt="Lumina — a rocket loops around the L above a moonlit Minecraft valley">
  </picture>
</p>

<p align="center">
  <strong>We’re building a space-themed Minecraft server.</strong><br>
  This is where we share the tools we build along the way.
</p>

## [slipway](https://github.com/LuminaMinecraft/slipway)

A Minecraft plugin can fail to load while the server keeps running. A check that only asks “is the server up?” would call that a successful update.

With **slipway**, you can ask for the line in the log that says your plugin actually started. It signs each release, verifies the files on the server and rolls back if the new version fails its checks.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/LuminaMinecraft/.github/main/assets/flow-dark.png">
    <img width="896" src="https://raw.githubusercontent.com/LuminaMinecraft/.github/main/assets/flow-light.png" alt="A crate, a sealed manifest, a potion and a server illustrate the release process. Pack, sign, test, roll out.">
  </picture>
</p>

Plugins update when the host restarts. For services that can run side by side, slipway keeps the old version serving players until the new one is ready.

**[Try it locally](https://github.com/LuminaMinecraft/slipway#try-it-on-your-own-machine)** · [Read the code](https://github.com/LuminaMinecraft/slipway) · [Report a bug](https://github.com/LuminaMinecraft/slipway/issues/new/choose)

---

[Contributing](https://github.com/LuminaMinecraft/.github/blob/main/CONTRIBUTING.md) · [Report a security issue privately](https://github.com/LuminaMinecraft/.github/security/advisories/new) · [Behind the pixel art](https://github.com/LuminaMinecraft/.github#pixel-art)
