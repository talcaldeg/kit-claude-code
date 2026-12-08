# Fuentes y fuerza de la evidencia

Leer cuando se pregunte de dónde sale una recomendación de la skill, cuánto confiar en ella o dónde
discrepan las fuentes, o para hallar la guía del fabricante de un modelo puntual. Compilado por
BipBop Labs en octubre de 2026; adaptado al español en noviembre de 2026.

## Cómo pesar la evidencia

- **Estudios independientes** (con método declarado): lo más fuerte, con dos límites: casi todos
  usaron modelos de 2024 y 2025, y miden exactitud de selección múltiple o restricciones simples,
  lejos de lo que hace el texto de un agente.
- **Guía de fabricantes** (Anthropic, OpenAI): amplia experiencia con modelos actuales, pero las
  cifras son internas, y cada uno ha revertido su consejo entre generaciones.
- **Síntesis de practicantes**: un repositorio aportó el encuadre; sus afirmaciones son opinión.

Cuando una recomendación decide algo, se prueba en el modelo en cuestión.

## Evidencia de cada recomendación

| Recomendación | Evidencia independiente | Fabricantes |
| --- | --- | --- |
| Solo el contexto que la tarea necesita | Fuerte (Levy 2024, NoLiMa 2025, Chroma 2025) | Coinciden |
| Menos instrucciones se cumplen mejor; lo importante primero | Fuerte (IFScale 2025; Harada 2025) | Coinciden |
| Sacar contradicciones; declarar la prioridad no basta | Fuerte (IHEval 2025; Geng 2026) | Coinciden |
| La tarea completa en un lugar | Un preprint grande (Laban 2025) | Coinciden |
| Paso a paso ayuda sin razonamiento integrado en matemática y lógica; poco con él | Fuerte (Sprague 2025; Wharton Report 2) | Coinciden |
| El razonamiento antes de la respuesta | Fuerte, cuatro estudios (Tam 2024; Format Tax 2026) | Coinciden |
| Formatos estrictos cuestan calidad en modelos chicos | Mixta: real en chicos y abiertos | Recomiendan esquemas |
| Autorrevisión sin señal externa rara vez ayuda | Fuerte (Stechly 2024; Kamoi 2024; RefineBench 2026) | Mixta |
| Una línea de rol no mejora la exactitud | Fuerte (Zheng 2024; Wharton Report 4) | La recomiendan para tono |
| Propinas, amenazas y apelaciones emotivas no sirven | Fuerte, el nulo mejor replicado (Wharton 1 y 3; Vaugrante 2024) | Coinciden |
| Cambios de redacción mueven resultados, menos en modelos grandes | Fuerte (Sclar 2024; Seleznyov 2025) | Coinciden |
| Propósito claro en la descripción de una herramienta mejora la elección | Moderada, preprints | Coinciden |
| Demasiadas herramientas empeoran la elección | Mixta; umbrales débiles | Sugieren unas 20 |
| Explicar la razón de una regla | No hay | Ambos la recomiendan |
| Instrucción positiva mejor que prohibición | Débil | Ambos la recomiendan |
| Mayúsculas y énfasis causan sobreaplicación | No hay | Ambos lo reportan |
| Describir el resultado en vez de guionar | No hay | Ambos, para modelos grandes |
| Los ejemplos se imitan y estrechan la conducta | No hay directa | Lo reportan |
| Documentos largos antes de la pregunta | No confirmada en modelos recientes | Anthropic reporta ganancia interna |
| Un delimitador (XML, Markdown) es mejor | No hay; ninguno gana | La consistencia es lo común |

## Dónde discrepan

- **Ejemplos**: la guía de mediados de 2026 dice que estrechan los modelos actuales. La skill los
  deja para formato y voz, probando con y sin.
- **Largo de las descripciones de herramientas**: la skill pide decir lo que el modelo no adivinaría
  y dejar al esquema lo que pueda cargar.
- **Recordatorios de verificar**: ayudan a unos modelos y hacen sobretrabajar a otros. La skill pide
  chequeos externos y usa recordatorios solo ante una falla observada.
- **Énfasis**: hay casos en que una instrucción enfática fue necesaria para una falla puntual. La
  skill lo permite en una línea por falla observada.
- **Dar la razón**: una cláusula, no un párrafo.
- **Iniciativa, verbosidad, formato, delegación**: los defaults cambian entre generaciones; se
  declaran explícitos.

## Guía de fabricantes

Anthropic:

- Prompting best practices: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
- Skill authoring best practices: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices
- Define tools: https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools
- Develop tests: https://platform.claude.com/docs/en/test-and-evaluate/develop-tests
- Effective context engineering for AI agents (sep-2025): https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- Writing effective tools for agents (sep-2025): https://www.anthropic.com/engineering/writing-tools-for-agents
- How we built our multi-agent research system (jun-2025): https://www.anthropic.com/engineering/multi-agent-research-system
- Demystifying evals for AI agents (ene-2026): https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents
- Harness design for long-running application development (mar-2026): https://www.anthropic.com/engineering/harness-design-long-running-apps
- The new rules of context engineering for Claude 5 generation models (jul-2026): https://claude.dev/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models/

OpenAI:

- Prompt guidance: https://developers.openai.com/api/docs/guides/prompt-guidance
- Function calling: https://developers.openai.com/api/docs/guides/function-calling
- Reasoning best practices: https://developers.openai.com/api/docs/guides/reasoning-best-practices
- Evaluation best practices: https://developers.openai.com/api/docs/guides/evaluation-best-practices

## Estudios independientes

- Levy, Jacoby, Goldberg. "Same Task, More Tokens." ACL 2024. https://arxiv.org/abs/2402.14848
- Modarressi et al. "NoLiMa." ICML 2025. https://arxiv.org/abs/2502.05167
- Hong, Troynikov, Huber. "Context Rot." Chroma, 2025 (sin revisión de pares). https://www.trychroma.com/research/context-rot
- Liu et al. "Lost in the Middle." TACL 2023. https://arxiv.org/abs/2307.03172
- Laban et al. "LLMs Get Lost In Multi-Turn Conversation." 2025. https://arxiv.org/abs/2505.06120
- Jaroslawicz et al. "How Many Instructions Can LLMs Follow at Once?" 2025. https://arxiv.org/abs/2507.11538
- Harada et al. "When Instructions Multiply." EMNLP 2025. https://arxiv.org/abs/2509.21051
- Zhang et al. "IHEval." NAACL 2025. https://arxiv.org/abs/2502.08745
- Geng et al. "Control Illusion." AAAI 2026. https://arxiv.org/abs/2502.15851
- Sprague et al. "To CoT or not to CoT?" ICLR 2025. https://arxiv.org/abs/2409.12183
- Meincke, Mollick et al. Prompting Science Reports 1 a 3, Wharton, 2025. https://arxiv.org/abs/2503.04818, https://arxiv.org/abs/2506.07142, https://arxiv.org/abs/2508.00614
- Basil et al. "Prompting Science Report 4: Playing Pretend." 2025. https://arxiv.org/abs/2512.05858
- Zheng et al. "When 'A Helpful Assistant' Is Not Really Helpful." EMNLP 2024. https://arxiv.org/abs/2311.10054
- Vaugrante, Niepert, Hagendorff. "A Looming Replication Crisis..." 2024. https://arxiv.org/abs/2409.20303
- Sclar et al. "Quantifying Language Models' Sensitivity..." ICLR 2024. https://arxiv.org/abs/2310.11324
- Seleznyov et al. "When Punctuation Matters." EMNLP 2025. https://arxiv.org/abs/2508.11383
- Tam et al. "Let Me Speak Freely?" EMNLP 2024. https://arxiv.org/abs/2408.02442
- Lee, D'Antoni, Berg-Kirkpatrick. "The Format Tax." 2026. https://arxiv.org/abs/2604.03616
- Stechly, Valmeekam, Kambhampati. "On the Self-Verification Limitations..." ICLR 2025. https://arxiv.org/abs/2402.08115
- Kamoi et al. "When Can LLMs Actually Correct Their Own Mistakes?" TACL 2024. https://arxiv.org/abs/2406.01297
- Lee et al. "RefineBench." 2025. https://arxiv.org/abs/2511.22173
- Hasan et al. "MCP Tool Descriptions Are Smelly!" 2026. https://arxiv.org/abs/2602.14878
- Schulhoff et al. "The Prompt Report." 2024. https://arxiv.org/abs/2406.06608

## Síntesis de practicantes

- Denis Shiryaev, `agents-best-practices` (MIT): https://github.com/DenisSergeevitch/agents-best-practices.
  De ahí vienen el paso de revisar si la falla es del texto antes de editarlo y el traspaso como
  instrucción operativa.
