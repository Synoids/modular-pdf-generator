# Agent Guidelines & Project Philosophy

This document outlines the architectural guidelines, coding conventions, and project philosophy for AI agents and developers working on this local PDF Generation workspace.

## 🧠 Project Philosophy
- **Simplicity Over Complexity:** Prioritize a functional programming approach over deeply nested class-based object-oriented architectures. If a function can return a ReportLab `Flowable`, use a function.
- **Separation of Concerns:** Keep document data (content) strictly separated from document layout (templates).
- **Scalability:** The architecture should make it trivially easy to add a new document type (template) or a new visual style (theme) without modifying the underlying `core` logic.

## 🏛️ Architecture Guidelines

### Folder Responsibilities
- `config/`: Global variables and settings only (page size, default margins).
- `core/`: Purely structural builders. Code here should **never** contain document-specific text or hardcoded logic for a single project.
  - `components.py`: Functions returning ReportLab elements (Paragraph, Table, Spacer).
  - `layout.py`: The `DocTemplate` wrapper and header/footer canvas drawing logic.
  - `themes.py`: Centralized style repository returning ReportLab `ParagraphStyle` dictionaries based on a theme string.
- `data/`: JSON or dictionary files storing the raw text/content of documents.
- `templates/`: Document blueprints. Scripts here map `data` structures to a sequence of `core.components` (the ReportLab *Story*).
- `outputs/`: Output directory. Should be `.gitignore`d. Filenames must use timestamps to prevent overwrite data loss.

### Coding Conventions
- **Naming Conventions:** Use `snake_case` for variables, functions, and filenames. Use `PascalCase` for classes (if any are absolutely necessary).
- **Function Signatures:** Reusable component functions must accept the `styles` dictionary as an argument, keeping components stateless regarding visual styling.
- **Extensibility:** When adding new features (like custom page numbering or new list styles), try to add it as an optional parameter to existing components rather than duplicating logic.

## 🛠️ Best Practices for Adding a New Template
1. Check `data/` structure: Design a JSON schema that makes logical sense for the document.
2. Build the template in `templates/<name>.py`.
3. Hook it up in `generate.py` by adding an `elif template_name == '<name>':` block.
4. Ensure the output utilizes the timestamp filename generator `generate_filename("<name>")`.

## 🚫 Design Limitations & Restrictions
- **Do not overwrite outputs:** Never hardcode an output filename as `"document.pdf"`. Always use timestamps.
- **No Overengineering:** Avoid creating complex class hierarchies for document pages unless the ReportLab canvas manipulation absolutely demands it.
- **Maintain Portability:** Avoid absolute paths outside the workspace directory. Ensure `os.path.join` is used for cross-platform compatibility (Windows/macOS/Linux).
