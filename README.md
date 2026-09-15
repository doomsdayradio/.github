# Doomsday Radio 📻
**Doomsday Github Dashboard**

A unique multimedia project featuring an interactive narrative universe, interactive games, radio production tools, and web services set in a dystopian future.

---

## 📊 Organization Overview

The Doomsday Radio organization is a comprehensive ecosystem of interconnected projects including:
- **Narrative & Lore**: Story foundation and world-building
- **Interactive Games**: Browser-based and interactive experiences
- **Radio Services**: News generation, weather, advertising, and production tools
- **Web Platforms**: Archive and official site
- **Infrastructure**: Streaming and orchestration systems

---

## 📂 Project Repository Map

### 🎮 **Games & Interactive Experiences**
| Repository | Language | Description |
|---|---|---|
| [**game-signaldecoder**](https://github.com/doomsdayradio/game-signaldecoder) | Python | Signal decoding game |
| [**game-unofuture**](https://github.com/doomsdayradio/game-unofuture) | Python | Uno-variant future game |
| [**game-stackbeam**](https://github.com/doomsdayradio/game-stackbeam) | HTML | Stack-based beam puzzle game |
| [**game-stacknoise**](https://github.com/doomsdayradio/game-stacknoise) | JavaScript | Stack noise challenge game |

### 📡 **Radio Services** (Backend)
| Repository | Language | Description |
|---|---|---|
| [**svc-news666**](https://github.com/doomsdayradio/svc-news666) | Python | Generate news from now until June 2066 |
| [**svc-wetter**](https://github.com/doomsdayradio/svc-wetter) | Python | Weather service |
| [**svc-werbung**](https://github.com/doomsdayradio/svc-werbung) | Python | Advertising service |
| [**svc-codechallenge**](https://github.com/doomsdayradio/svc-codechallenge) | Python | Code challenge service |
| [**svc-bandhelper**](https://github.com/doomsdayradio/svc-bandhelper) | Python | Helper scripts for band concepts |
| [**svc-design**](https://github.com/doomsdayradio/svc-design) | CSS | Doomsday Radio CD design |

### 🌍 **Web & Frontend**
| Repository | Language | Description |
|---|---|---|
| [**site**](https://github.com/doomsdayradio/site) | JavaScript | Official Doomsday Radio website |
| [**archiv**](https://github.com/doomsdayradio/archiv) | JavaScript | Archive of content and media |

### 📚 **Story & Content**
| Repository | Language | Description |
|---|---|---|
| [**lore**](https://github.com/doomsdayradio/lore) | Python | The doomsday story and source of all things in doomsday radio |
| [**lore-judge**](https://github.com/doomsdayradio/lore-judge) | Various | Evaluation system for lore compliance |
| [**notes**](https://github.com/doomsdayradio/notes) | Markdown | Project notes and documentation |

### 🛠️ **Production & Infrastructure**
| Repository | Language | Description |
|---|---|---|
| [**radio-production**](https://github.com/doomsdayradio/radio-production) | Python | Radio production toolkit |
| [**radio-orchestrator**](https://github.com/doomsdayradio/radio-orchestrator) | Various | Orchestration system for radio services |
| [**vm-doomsday-stream**](https://github.com/doomsdayradio/vm-doomsday-stream) | Shell | Virtual machine setup for streaming |

---

## 🏗️ Architecture Overview

```
┌─────────────────────────────────────────────────────────────┐
│                    DOOMSDAY RADIO UNIVERSE                   │
├─────────────────────────────────────────────────────────────┤
│                                                               │
│  ┌─────────────────┐  ┌──────────────────┐  ┌────────────┐  │
│  │ LORE & CONTENT  │  │   GAMES & UX     │  │   WEB      │  │
│  │                 │  │                  │  │            │  │
│  │ • lore          │  │ • game-*         │  │ • site     │  │
│  │ • lore-judge    │  │ • archiv         │  │ • archiv   │  │
│  │ • notes         │  │                  │  │            │  │
│  └────────┬────────┘  └─────────┬────────┘  └─────┬──────┘  │
│           │                     │                  │          │
│           └─────────────────────┼──────────────────┘          │
│                                 │                             │
│                    ┌────────────▼─────────────┐               │
│                    │   RADIO SERVICES (svc-*) │               │
│                    │                          │               │
│                    │ • news666                │               │
│                    │ • wetter                 │               │
│                    │ • werbung                │               │
│                    │ • codechallenge          │               │
│                    │ • bandhelper             │               │
│                    │ • design                 │               │
│                    └────────────┬─────────────┘               │
│                                 │                             │
│                    ┌────────────▼─────────────┐               │
│                    │  INFRASTRUCTURE & OPS    │               │
│                    │                          │               │
│                    │ • radio-production       │               │
│                    │ • radio-orchestrator     │               │
│                    │ • vm-doomsday-stream     │               │
│                    └──────────────────────────┘               │
│                                                               │
└─────────────────────────────────────────────────────────────┘
```

---

## 🎯 Quick Start

1. **Explore the Lore**: Start with [**lore**](https://github.com/doomsdayradio/lore) to understand the Doomsday Radio universe
2. **Play the Games**: Try interactive games in the [**game-***](https://github.com/doomsdayradio?q=game-) repositories
3. **Visit the Site**: Check out the [**site**](https://github.com/doomsdayradio/site) for the main web presence
4. **Deploy Services**: Use [**radio-orchestrator**](https://github.com/doomsdayradio/radio-orchestrator) to run the full ecosystem

---

## 📊 Repository Statistics

| Category | Count | Primary Language |
|---|---|---|
| **Games** | 4 | Python, HTML, JavaScript |
| **Radio Services** | 6 | Python |
| **Web & Frontend** | 2 | JavaScript |
| **Story & Content** | 3 | Python, Markdown |
| **Infrastructure** | 3 | Python, Shell |
| **Dashboard** | 1 | - |
| **Total Repositories** | 19 | — |

---

## 🔗 Key Technologies

- **Backend**: Python (primary language across services)
- **Frontend**: JavaScript, HTML, CSS
- **Infrastructure**: Shell scripting, Docker/VM technologies
- **Data**: Markdown documentation and Python-based systems

---

## 📝 Contributing

Each repository maintains its own documentation and contribution guidelines. Visit individual projects to learn about their specific workflows and how to contribute.

---

## 📬 Project Structure

The `.github` repository serves as the central hub for organization-wide configuration, documentation, and this dashboard. Check [**notes**](https://github.com/doomsdayradio/notes) for additional project documentation and planning.

---

*Last Updated: 2026-09-15*
*Dashboard Version: 1.0*
