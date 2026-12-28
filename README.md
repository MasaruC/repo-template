# Nombre del Proyecto

<!--
  Este repositorio nació a partir de MasaruC/repo-template.
  Al ejecutar la skill global `repo-bootstrapper`, este README se actualiza
  automáticamente a partir del stack y archivos reales del proyecto.
-->

Descripción breve del propósito del proyecto, el problema que resuelve y sus principales características.

## Stack Tecnológico

- **Lenguaje / Runtime:** _Por definir_
- **Framework principal:** _Por definir_
- **Pruebas:** _Por definir_

## Requisitos Previos

- Git
- _Dependencias adicionales del stack_

## Instalación y Uso

```bash
git clone https://github.com/OWNER/REPO.git
cd REPO
```

## Metodología de Trabajo

Este proyecto sigue **GitHub Flow + Conventional Commits 1.0.0 + SemVer 2.0.0**.

- Lee [CONTRIBUTING.md](CONTRIBUTING.md) antes de crear ramas, commits o Pull Requests.
- Lee [docs/GITHUB_BOARD_GUIDE.md](docs/GITHUB_BOARD_GUIDE.md) para gestionar Issues y el tablero del proyecto.

## Estructura del Repositorio

```text
.
├── .agents/skills/github-issues-board/   # Skill local de Antigravity para el tablero de Issues
├── .github/
│   ├── ISSUE_TEMPLATE/                   # Formularios YAML de bug, feature y tarea
│   ├── workflows/pr-lint.yml             # Validación automática de títulos de PR
│   └── PULL_REQUEST_TEMPLATE.md          # Plantilla base de Pull Requests
├── docs/GITHUB_BOARD_GUIDE.md            # Directrices del tablero para el equipo
├── CONTRIBUTING.md                       # Directrices de ramas, commits y PRs
└── README.md
```
