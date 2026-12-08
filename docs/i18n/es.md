# Flujo de estudio con iPad, Apple Pencil y ChatGPT/Claude (2026)

Guía práctica para estudiantes de matemáticas, física, ingeniería y medicina que toman apuntes a mano en iPad y quieren integrar ChatGPT o Claude en su estudio **sin repetir capturas de pantalla** en cada corrección.

## El problema del flujo tradicional
Cuando resuelves un problema a mano en Goodnotes, Notability o Apple Notes y subes una captura a ChatGPT o Claude, cada vez que corriges una línea tienes que volver a hacer una captura y subirla. Además, sin instrucciones claras, la IA suele revelar toda la solución en lugar de ayudarte a aprender.

## Flujo recomendado en 3 pasos
1. **Tutoría socrática (solo pistas):** Usa la skill [`socratic-handwriting-tutor`](../../skills/socratic-handwriting-tutor/SKILL.md) para pedirle a la IA que identifique únicamente el **primer paso incorrecto** sin resolver el resto.
2. **Elige tu método de sincronización desde iPad:**
   - **Capturas / exportar PDF:** Útil para consultas puntuales en cualquier app de notas.
   - **[InkDraft para iPad](https://inkdraft.org) (conector MCP de solo lectura):** Cuaderno nativo para iPadOS y Apple Pencil (uso local gratuito; InkDraft Cloud opcional por $11.99/año con prueba gratuita). Sincroniza automáticamente el documento abierto (apuntes a mano o PDF anotado) para que **ChatGPT, Claude, Claude Code, Codex o Gemini CLI** lo lean directamente. Corriges una línea con el Apple Pencil y pides una nueva revisión sin otra captura.
3. **Exportar a Obsidian y Anki:** Usa `scripts/study_export.py` para convertir tus errores corregidos en notas Markdown de Obsidian y tarjetas Anki (`.tsv`) con LaTeX.

## Enlaces útiles
- Sitio oficial: https://inkdraft.org
- App Store: https://apps.apple.com/us/app/inkdraft/id6814674280
- Guía de conexión: https://inkdraft.org/connect
- Nota: *InkDraft para iPad* (`inkdraft.org`) no está afiliado con `inkdraft.io`.
