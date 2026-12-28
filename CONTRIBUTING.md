# Guía de Contribución

Gracias por contribuir a este proyecto. Este repositorio adopta una metodología estándar, simple y trazable pensada para equipos de ingeniería de software (compatible con proyectos universitarios de 4° año de Ingeniería Informática y entornos profesionales):

- **Flujo de ramas:** [GitHub Flow](https://docs.github.com/en/get-started/using-github/github-flow)
- **Mensajes de commit y títulos de PR:** [Conventional Commits 1.0.0](https://www.conventionalcommits.org/es/v1.0.0/)
- **Versionado:** [Semantic Versioning (SemVer 2.0.0)](https://semver.org/lang/es/)
- **Trazabilidad:** Todo trabajo relevante parte de un **Issue**, vive en una **rama corta**, entra por **Pull Request (PR)** y cierra el Issue con `Closes #N`.

---

## Configuración actual del equipo

| Parámetro | Valor |
| --- | --- |
| **Perfil de equipo** | `{{TEAM_PROFILE}}` |
| **Integrantes** | {{TEAM_SIZE}} |
| **Estrategia de ramas** | {{BRANCH_STRATEGY}} |
| **Aprobaciones requeridas en `main`** | {{REVIEW_RULES}} |
| **Método de integración** | Squash merge + eliminación automática de rama |

---

## 1. Flujo de ramas (GitHub Flow)

1. **`main` siempre debe estar estable** y lista para demostración o despliegue. No se hace *push* directo ni *force push* a `main`.
2. Crea una rama corta desde `main` vinculada a un Issue:
   ```text
   <tipo>/<numero-issue>-<descripcion-corta>
   ```
   Ejemplos:
   - `feat/12-registro-usuario`
   - `fix/19-calculo-iva`
   - `docs/24-guia-instalacion`
3. Realiza commits pequeños, claros y atómicos.
4. Abre un **Pull Request** hacia `main` usando la plantilla del repositorio e incluye `Closes #12` en la descripción.
5. Verifica que el check automático **`Validate PR Title`** y las pruebas pasen en verde.
6. Una vez obtenidas las aprobaciones necesarias, realiza **Squash and merge** para mantener el historial de `main` limpio.

---

## 2. Convención de Commits (Conventional Commits 1.0.0)

Todos los commits y títulos de Pull Request deben seguir la estructura:

```text
<tipo>(<alcance opcional>): <descripción en minúscula e imperativo>
```

| Tipo | Uso | Impacto en SemVer |
| --- | --- | --- |
| `feat` | Nueva funcionalidad visible para el usuario o API | `MINOR` (`0.x.0`) |
| `fix` | Corrección de un error | `PATCH` (`0.0.x`) |
| `docs` | Cambios exclusivamente en documentación | Sin cambio de versión |
| `style` | Formato, espacios o estilo sin alterar lógica | Sin cambio de versión |
| `refactor` | Reestructuración de código sin cambiar comportamiento | Sin cambio de versión |
| `perf` | Mejora medible de rendimiento | `PATCH` (`0.0.x`) |
| `test` | Adición o ajuste de pruebas | Sin cambio de versión |
| `build` | Sistema de compilación o dependencias | Según impacto |
| `ci` | Workflows de integración continua | Sin cambio de versión |
| `chore` | Tareas de mantenimiento general | Sin cambio de versión |
| `revert` | Reversión de un commit previo | Según commit revertido |

Si un cambio rompe compatibilidad hacia atrás, añade `!` tras el tipo/alcance (por ejemplo, `feat(api)!: cambiar formato de respuesta`) o un pie `BREAKING CHANGE:` — esto implica un salto `MAJOR` (`x.0.0`).

**{{COMMIT_RULES}}**

Ejemplos válidos:
- `feat(auth): agregar validación de token JWT`
- `fix(db): corregir conexión duplicada al reiniciar`
- `docs: actualizar instrucciones de instalación en Windows`
- `test(pedidos): cubrir caso de carrito vacío`

---

## 3. Reglas de Pull Request y Revisión

- Un PR debe responder a **un único Issue** o cambio cohesivo.
- El título del PR se valida automáticamente mediante `.github/workflows/pr-lint.yml`.
- **Revisión esperada:** {{REVIEW_RULES}}
- Al revisar un PR, verifica:
  1. Que cumpla los criterios de aceptación del Issue vinculado.
  2. Que las pruebas y verificaciones estén en verde.
  3. Que no haya código muerto, secretos ni cambios fuera de alcance.
  4. Comentarios constructivos y accionables.

---

## 4. Definition of Done (DoD)

Una tarea se considera **terminada** solo cuando:

- [ ] El código o documento está en una rama revisada mediante PR hacia `main`.
- [ ] Las pruebas relevantes y los checks de CI pasan.
- [ ] La documentación afectada está actualizada.
- [ ] El Issue vinculado está cerrado o movido a `Done` en el tablero del proyecto.
