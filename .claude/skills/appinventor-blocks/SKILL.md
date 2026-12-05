---
name: appinventor-blocks
description: Blockly XML patterns for App Inventor .bky files. Use when writing logic for navigation, lists, TinyDB, conditions and phone actions.
---

A `.bky` is `<xml>` containing top-level blocks, each with a unique `id` and `x`/`y`.

Patterns:
- Event: `component_event` with `<mutation component_type instance_name event_name>`, a `COMPONENT_SELECTOR` field and a `DO` statement.
- Open screen: `controls_openAnotherScreen`, value `SCREEN` as a text block.
- Close screen: `controls_closeScreen`.
- Global: `global_declaration`, field `NAME`.
- Read or write a global: `lexical_variable_get` / `lexical_variable_set`, field `VAR` is `global <name>`.
- Set or get a property: `component_set_get` with `set_or_get`, `property_name`, field `PROP`.
- Method: `component_method` with `method_name`, argument values like `TAG`, `VALUETOSTORE`.
- Lists: `lists_create_with` (items count in mutation, `ADD0`..), `lists_pick_random_item`, `lists_select_item`, `lists_length`, `lists_add_items`.
- Maths and logic: `math_number`, `math_add`, `math_compare`, `controls_if`, `logic_compare`.
- Text: `text`, `text_join`, `text_isEmpty`.

Keep lists that belong together the same length. A student should be able to read each event top to bottom.
