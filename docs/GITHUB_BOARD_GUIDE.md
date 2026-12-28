# Guía del Tablero de GitHub Issues y Projects

Esta guía describe cómo todo el equipo (use o no Antigravity) debe registrar, priorizar y dar seguimiento al trabajo usando **GitHub Issues** y **GitHub Projects v2**.

---

## 1. Columnas del Tablero Kanban

| Columna | Significado | Quién la mueve |
| --- | --- | --- |
| **`Backlog`** | Ideas, bugs reportados o tareas pendientes aún no refinadas. | Cualquier miembro |
| **`Ready`** | Issues refinados con criterios de aceptación claros y listos para tomarse. | Líder técnico / equipo en planning |
| **`In Progress`** | Trabajo activo con un responsable asignado y rama creada. | Quien desarrolla el Issue |
| **`In Review`** | Pull Request abierto vinculado (`Closes #N`) esperando revisión o CI. | Quien abre el PR |
| **`Done`** | PR fusionado en `main` y criterios de aceptación cumplidos. | Automático al cerrar Issue / revisor |

> **Regla WIP (Work In Progress):** Evita tener más de **2 Issues en `In Progress`** por integrante a la vez.

---

## 2. Taxonomía de Labels

### Tipo (`type:*`)
- `type:bug` — Error o comportamiento incorrecto.
- `type:feature` — Nueva funcionalidad.
- `type:task` — Tarea técnica, refactor, CI o mantenimiento.
- `type:docs` — Mejoras o creación de documentación.

### Prioridad (`priority:*`)
- `priority:high` — Bloquea entregas, rompe funcionalidad crítica o debe entrar en la iteración actual.
- `priority:medium` — Importante pero sin urgencia inmediata.
- `priority:low` — Mejora deseable o tarea postergable.

### Estado especial (`status:*`)
- `status:blocked` — Detenido por dependencia externa o decisión pendiente (explica el motivo en un comentario).

### Colaboración
- `good first issue` — Ideal para incorporarse al repositorio.

---

## 3. Ciclo de vida de un Issue

1. **Crear** el Issue usando una de las plantillas de `.github/ISSUE_TEMPLATE/` (`bug_report`, `feature_request` o `task`).
2. **Clasificar** con un label `type:*` y uno `priority:*`.
3. **Asignar** responsable y mover a `Ready` → `In Progress` al iniciar la rama.
4. **Vincular** el PR incluyendo `Closes #<número>` en el cuerpo del Pull Request.
5. **Mover** a `In Review` cuando el PR esté listo para revisión (no en *Draft*).
6. **Cerrar** automáticamente cuando el PR se fusione en `main` y verificar que pase a `Done`.

---

## 4. Uso rápido desde terminal (`gh`)

```bash
# Listar issues abiertos
gh issue list

# Ver detalle de un issue
gh issue view 12

# Crear un issue rápido
gh issue create --title "feat: ejemplo" --label "type:feature,priority:medium"
```

Si usas **Antigravity**, este repositorio incluye la skill local `.agents/skills/github-issues-board/`, que ayuda a crear, consultar, mover y mantener al día los Issues y el tablero automáticamente.
