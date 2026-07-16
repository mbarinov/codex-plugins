# mbarinov Codex Plugins

A personal marketplace for Codex plugins I use to make research, design, and build workflows sharper, more repeatable, and easier to start.

Right now the marketplace includes two plugins: **Crypto Investing** and **Design iOS Apps**.

## 🚀 Install

Add this marketplace to Codex:

```bash
codex plugin marketplace add mbarinov/codex-plugins --ref main
```

Install the Crypto Investing plugin:

```bash
codex plugin add crypto-investing@mbarinov-codex-plugins
```

Install the Design iOS Apps plugin:

```bash
codex plugin add design-ios-apps@mbarinov-codex-plugins
```

After installing, start a new Codex thread so the plugin loads cleanly.

## 🧠 Crypto Investing

**Crypto Investing** is a crypto-native research assistant for market regimes, token diligence, ETF flows, DeFi risk, portfolio monitoring, and investment memos.

It is built for questions like:

- Is crypto in a bull market, bear market, or transition phase?
- Are ETF outflows becoming a real liquidity signal?
- Which tokens deserve deeper diligence?
- Where are the unlock, float, FDV, or incentive risks?
- Is a DeFi protocol’s risk profile improving or getting worse?
- What changed in my crypto portfolio since the last review?
- Can these notes become a clean investment memo?

It is research support only. It does **not** give buy/sell instructions, execute trades, handle wallets, provide custody guidance, or replace legal, tax, or financial advice.

## 📱 Design iOS Apps

**Design iOS Apps** helps design, critique, plan, and verify SwiftUI-first iOS and iPadOS app experiences against Apple Human Interface Guidelines, typography quality, accessibility, and Simulator evidence.

It is built for questions like:

- Does this iOS screen follow Apple platform conventions?
- Is the typography hierarchy clear and resilient under Dynamic Type?
- What are the VoiceOver, contrast, touch target, and reduced-motion risks?
- How should this selected mockup become SwiftUI components, states, and previews?
- Does this running SwiftUI app hold up across iPhone and iPad simulators?
- What screenshots and UI-tree evidence should we capture before calling the design done?

It composes with existing Product Design and Build iOS Apps workflows when available, while owning the iOS-specific HIG, typography, accessibility, and simulator-design-verification layer.

## ✨ Example Prompts

Classify the market:

```text
@Crypto Investing Is crypto in a bull market, bear rally, or neutral transition? Use BTC trend, ETF flows, stablecoin supply, breadth, and funding. Give me the phase score and decision posture.
```

Monitor ETF pressure:

```text
@Crypto Investing Review this BTC and ETH ETF flow export. Flag outflow pressure, largest redemption days, and what it implies for crypto liquidity.
```

Screen a token universe:

```text
@Crypto Investing Score this DeFi token list and rank the names that deserve deeper diligence.
```

Review tokenomics:

```text
@Crypto Investing Analyze this unlock schedule for the next 90 days and show the main pressure points.
```

Assess DeFi risk:

```text
@Crypto Investing Diligence this lending protocol. Focus on oracle design, liquidations, bad debt, governance, incentives, and contagion paths.
```

Write a memo:

```text
@Crypto Investing Turn these notes and tables into a crypto investment committee memo. Keep source freshness and open questions explicit.
```

Critique an iOS screen:

```text
@Design iOS Apps Critique this iOS settings screen for HIG fit, typography, Dynamic Type, VoiceOver risks, and SwiftUI fixes.
```

Plan SwiftUI implementation:

```text
@Design iOS Apps Plan this selected mockup as SwiftUI components, state, previews, accessibility, typography, and Simulator verification.
```

Verify in Simulator:

```text
@Design iOS Apps Verify this SwiftUI app in Simulator across iPhone and iPad sizes, Dynamic Type, and accessibility.
```

## 📦 What’s Inside

```text
.agents/plugins/marketplace.json
plugins/crypto-investing/
plugins/design-ios-apps/
```

Marketplace name:

```text
mbarinov-codex-plugins
```
