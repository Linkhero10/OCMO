# OCMO Visual Explainer Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [x]`) syntax for tracking.

**Goal:** Construir un HTML local animado que explique qué haría OCMO con la base y cómo difiere de los modelos existentes, sin presentar resultados ficticios como evidencia.

**Architecture:** Un único `index.html` autocontenido contiene estructura, estilos, datos demostrativos y lógica de interacción. Un test Python analiza el archivo como contrato estático; Playwright realiza la verificación visual y funcional.

**Tech Stack:** HTML5, CSS, JavaScript nativo, Python `unittest`, Playwright CLI.

---

### Task 1: Contrato verificable

**Files:**
- Create: `Productos/prototipo_visual_ocmo/tests/test_prototype.py`

- [x] **Step 1:** Escribir pruebas que exijan las vistas, L0-L4, diez modelos,
  advertencia ficticia, controles accesibles y ausencia de `http://`/`https://`.
- [x] **Step 2:** Ejecutar `python -m unittest Productos/prototipo_visual_ocmo/tests/test_prototype.py -v` y confirmar fallo por ausencia de `index.html`.
- [x] **Step 3:** Conservar la prueba como contrato del producto.

### Task 2: Aplicación autocontenida

**Files:**
- Create: `Productos/prototipo_visual_ocmo/index.html`
- Create: `Productos/prototipo_visual_ocmo/README.md`

- [x] **Step 1:** Construir el shell responsive con navegación Recorrido,
  Resultado esperado, Comparación y Estado real.
- [x] **Step 2:** Añadir el flujo entrada→L0→L4, documentos ficticios y controles
  reproducir, pausar, reiniciar y avanzar.
- [x] **Step 3:** Añadir expediente, cronología, grafo de objetos, dos vistas de
  proceso, evidencia y abstención.
- [x] **Step 4:** Añadir matriz comparativa de diez modelos sin ranking global.
- [x] **Step 5:** Añadir matriz de madurez real y documentación de uso.
- [x] **Step 6:** Ejecutar el test estático y obtener `OK`.

### Task 3: FARO y verificación visual

**Files:**
- Modify: `_FARO/repo_index/artifact_map.yaml`
- Modify: `_FARO/memory-bank/active-context.md`
- Modify: `_FARO/memory-bank/decisions.jsonl`
- Create: `Auditoria/OCMO_VISUAL_EXPLAINER_AUDIT_2026_07_26.md`

- [x] **Step 1:** Registrar el prototipo como producto demostrativo no empírico.
- [x] **Step 2:** Abrir el HTML en Playwright en 1440×900 y 390×844.
- [x] **Step 3:** Navegar las cuatro vistas, ejecutar la animación y comprobar
  que no haya overflow, solapamientos ni errores de consola.
- [x] **Step 4:** Guardar capturas en `Productos/prototipo_visual_ocmo/output/playwright/`.
- [x] **Step 5:** Ejecutar nuevamente el test estático y revisar `git diff`.
