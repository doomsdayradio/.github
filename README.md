# Doomsday Radio

A multimedia project centered around an interactive narrative universe, interactive games, radio production tools, and web services set in a dystopian future.

## Organization Overview

The Doomsday Radio organization is a collection of interconnected projects:

- Narrative and lore that forms the foundation of the universe
- Interactive games and browser-based experiences
- Radio services for news generation, weather, and advertising
- Web platforms for the archive and main site
- Production and infrastructure systems for streaming and orchestration

## Repositories

Alle repos downloaden mit gh:

Windows:

```ps1
gh repo list doomsdayradio --limit 1000 --json name -q ".[].name" | ForEach-Object { gh repo clone "doomsdayradio/$_" }
```

Linux:

```sh
gh repo list doomsdayradio --limit 1000 --json name -q '.[].name' | xargs -n 1 -I {} gh repo clone doomsdayradio/{}
```

### Games

- [game-signaldecoder](https://github.com/doomsdayradio/game-signaldecoder) - Python
- [game-unofuture](https://github.com/doomsdayradio/game-unofuture) - Python
- [game-stackbeam](https://github.com/doomsdayradio/game-stackbeam) - HTML
- [game-stacknoise](https://github.com/doomsdayradio/game-stacknoise) - JavaScript

### Services

- [svc-news666](https://github.com/doomsdayradio/svc-news666) - News from 2026, reconstructed from the perspective of 2222
- [svc-wetter](https://github.com/doomsdayradio/svc-wetter) - Weather data, audio and static reports
- [svc-werbung](https://github.com/doomsdayradio/svc-werbung) - Spotnik advertising pipeline
- [svc-codechallenge](https://github.com/doomsdayradio/svc-codechallenge) - Daily Morse challenge generation and publishing
- [svc-unofuture](https://github.com/doomsdayradio/svc-unofuture) - Uno Future audio production
- [svc-weltuntergangsgeschichten](https://github.com/doomsdayradio/svc-weltuntergangsgeschichten) - Apocalyptic story recordings
- [svc-bandhelper](https://github.com/doomsdayradio/svc-bandhelper) - Band concepts and media helpers
- [svc-design](https://github.com/doomsdayradio/svc-design) - Shared design system

### Web and Frontend

- [site](https://github.com/doomsdayradio/site) - JavaScript
- [archiv](https://github.com/doomsdayradio/archiv) - JavaScript

### Story and Content

- [lore](https://github.com/doomsdayradio/lore) - Python - The doomsday story and source of all things in doomsday radio
- [lore-judge](https://github.com/doomsdayradio/lore-judge) - Evaluation system for lore compliance
- [notes](https://github.com/doomsdayradio/notes) - Project notes and documentation

### Production and Infrastructure

- [radio-production](https://github.com/doomsdayradio/radio-production) - Python
- [radio-orchestrator](https://github.com/doomsdayradio/radio-orchestrator) - Orchestration system for radio services
- [vm-doomsday-stream](https://github.com/doomsdayradio/vm-doomsday-stream) - Shell

## Getting Started

Start with the [lore](https://github.com/doomsdayradio/lore) repository to understand the Doomsday Radio universe. Check the [site](https://github.com/doomsdayradio/site) for the main web presence and the individual game repositories for interactive experiences.

## Technologies

The organization primarily uses Python for backend services, JavaScript for web frontends, and shell scripting for infrastructure. Documentation is maintained in Markdown across the [notes](https://github.com/doomsdayradio/notes) repository.

## Contributing

Each repository maintains its own documentation and contribution guidelines. Visit individual projects to learn about their specific workflows.
