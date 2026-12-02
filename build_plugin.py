"""Build the Hillside 2001 theme plugin for PyCharm and other JetBrains IDEs.

Writes build/Hillside2001.jar (install from disk) and standalone .icls editor
schemes. Every color comes from the palettes below, which mirror the approved
HTML preview in index.html.
"""

import glob
import json
import subprocess
import zipfile
from pathlib import Path
from xml.dom import minidom
from xml.etree import ElementTree as ET

from icons import FILES, FOLDERS, ICONS, MAPPING, svg

VERSION = "1.2.1"
ROOT = Path(__file__).parent
OUT = ROOT / "build"

DAY = {
    "id": "Hillside2001", "name": "Hillside 2001", "dark": False, "parent": "Default",
    "face": "#ECE9D8", "ink": "#1A1A1A", "muted": "#6E6B5E", "border": "#ACA899", "hover": "#C6D3F7",
    "title": "#0058EE", "title_off": "#7A96DF", "frame": "#0831D9", "ui_parent": "ExperimentalLight",
    "pane": "#D6DFF7", "pane_head": "#7BA2E7",
    "field": "#FFFFFF", "field_border": "#7F9DB9", "btn1": "#FFFFFF", "btn2": "#E3E0D0", "btn_border": "#003C74",
    "sel": "#316AC5", "sel_off": "#C1D2EE", "focus": "#F8B330", "gold": "#FFC83C",
    "green": "#2FB12F", "green2": "#8FE08F", "red": "#E0461B", "tooltip": "#FFFFE1", "link": "#0046D5",
    "search": "#FFE27A", "under_caret": "#E4ECFB", "write_caret": "#FCE3C4",
    "editor": "#FFFFFF", "gutter": "#F5F4EA", "line_num": "#8C8A7E", "line_num_cur": "#1A1A1A",
    "text": "#1A1A1A", "cur": "#FFF7D1", "bp": "#FBE3DC", "caret": "#000000", "guide": "#E4E1D3",
    "k": "#0046D5", "s": "#2A7D1C", "d": "#3C7A3C", "n": "#C45A00", "c": "#7A7A5C", "at": "#9B3FB5",
    "b": "#00838F", "sf": "#A0429C", "fn": "#003C8F", "cl": "#8B4A00",
}

NIGHT = {
    "id": "Hillside2001Night", "name": "Hillside 2001 Night", "dark": True, "parent": "Darcula",
    "face": "#2F2D28", "ink": "#E6E3D3", "muted": "#9C9888", "border": "#45423A", "hover": "#3B4A75",
    "title": "#163FA8", "title_off": "#2F3F6B", "frame": "#0C2A7A", "ui_parent": "ExperimentalDark",
    "pane": "#1A2340", "pane_head": "#2A3B6B",
    "field": "#1E1C18", "field_border": "#5F7096", "btn1": "#4A473F", "btn2": "#3A3832", "btn_border": "#6E8BD8",
    "sel": "#316AC5", "sel_off": "#2A3B6B", "focus": "#F8B330", "gold": "#FFC83C",
    "green": "#2FB12F", "green2": "#1E7A1E", "red": "#E0461B", "tooltip": "#3B3933", "link": "#8FB4FF",
    "search": "#6B5A1E", "under_caret": "#25345A", "write_caret": "#4A3520",
    "editor": "#121A2E", "gutter": "#172038", "line_num": "#5F7096", "line_num_cur": "#FFC83C",
    "text": "#E6E3D3", "cur": "#1D2944", "bp": "#3B1F27", "caret": "#FFC83C", "guide": "#24304D",
    "k": "#5C9DFF", "s": "#7FD45A", "d": "#6DB56A", "n": "#FFA94D", "c": "#8A9078", "at": "#D08CFF",
    "b": "#4FD1D9", "sf": "#E38BDE", "fn": "#8FC1FF", "cl": "#FFC83C",
}

BOLD, ITALIC = 1, 2
WAVE = 2


def ui_keys(p: dict) -> dict:
    """Map a palette to IntelliJ UI keys for the .theme.json file."""
    white = "#FFFFFF"
    return {
        "*": {
            "background": p["face"], "foreground": p["ink"], "infoForeground": p["muted"],
            "disabledForeground": p["muted"], "selectionBackground": p["sel"], "selectionForeground": white,
            "selectionInactiveBackground": p["sel_off"], "selectionBackgroundInactive": p["sel_off"],
            "borderColor": p["border"], "separatorColor": p["border"], "focusColor": p["focus"],
            "hoverBackground": p["hover"],
        },
        "TitlePane.background": p["title"], "TitlePane.inactiveBackground": p["title_off"],
        "MainToolbar.background": p["title"], "MainToolbar.separatorColor": p["frame"],
        "MainToolbar.Dropdown.transparentHoverBackground": "#FFFFFF33", "MainToolbar.borderColor": p["frame"],
        # project header colors draw a gradient over the toolbar, so each one starts from the title blue
        **{f"RecentProject.Color{i}.MainToolbarGradientStart": p["title"] for i in range(1, 10)},
        "MainWindow.background": p["face"], "Panel.background": p["face"], "SidePanel.background": p["pane"],
        "ToolWindow.background": p["pane"], "ToolWindow.Header.background": p["pane_head"],
        "ToolWindow.Header.inactiveBackground": p["pane"], "ToolWindow.Stripe.background": p["pane_head"],
        "ToolWindow.Stripe.borderColor": p["frame"], "ToolWindow.Stripe.separatorColor": p["frame"],
        "ToolWindow.Button.selectedBackground": p["sel"], "ToolWindow.Button.hoverBackground": p["hover"],
        "ToolWindow.Button.selectedForeground": white, "ToolWindow.borderColor": p["frame"],
        "ToolWindow.Header.borderColor": p["frame"],
        "ToolWindow.HeaderTab.underlineColor": p["gold"],
        "Tree.background": p["pane"], "Tree.selectionBackground": p["sel"], "Tree.selectionForeground": white,
        "Tree.selectionInactiveBackground": p["sel_off"],
        "EditorTabs.background": p["face"], "EditorTabs.underlinedTabBackground": p["editor"],
        "EditorTabs.underlineColor": p["gold"], "EditorTabs.inactiveUnderlineColor": p["border"],
        "EditorTabs.underlineHeight": 3, "EditorTabs.hoverBackground": p["hover"],
        "EditorTabs.borderColor": p["border"],
        # the New UI parent rounds the underline (arc 4) and fades inactive tabs, the mock wants flat square tabs
        "EditorTabs.underlineArc": 0, "EditorTabs.unselectedAlpha": 1.0, "EditorTabs.unselectedBlend": 1.0,
        "EditorTabs.underTabsBorderColor": p["border"], "EditorTabs.underlinedBorderColor": p["border"],
        "EditorTabs.inactiveUnderlinedTabBackground": p["editor"], "EditorTabs.tabInsets": "-4,10,-4,10",
        "DefaultTabs.underlineColor": p["gold"], "DefaultTabs.underlineHeight": 3,
        "Button.startBackground": p["btn1"], "Button.endBackground": p["btn2"],
        "Button.startBorderColor": p["btn_border"], "Button.endBorderColor": p["btn_border"],
        "Button.foreground": p["ink"], "Button.focusedBorderColor": p["focus"], "Button.arc": 6,
        "Button.default.startBackground": p["sel"], "Button.default.endBackground": p["sel"],
        "Button.default.foreground": white, "Button.default.startBorderColor": p["frame"],
        "Button.default.endBorderColor": p["frame"], "Button.default.focusedBorderColor": p["focus"],
        "Component.focusColor": p["focus"], "Component.focusedBorderColor": p["focus"],
        "Component.borderColor": p["field_border"],
        "TextField.background": p["field"], "TextArea.background": p["field"],
        "ComboBox.background": p["field"], "ComboBox.nonEditableBackground": p["field"],
        "ProgressBar.progressColor": p["green"], "ProgressBar.passedColor": p["green"],
        "ProgressBar.failedColor": p["red"], "ProgressBar.trackColor": p["field"],
        "ProgressBar.indeterminateStartColor": p["green"], "ProgressBar.indeterminateEndColor": p["green2"],
        "StatusBar.background": p["face"], "StatusBar.borderColor": p["border"],
        "MenuBar.background": p["face"], "PopupMenu.background": p["field"],
        "MenuItem.selectionBackground": p["sel"], "MenuItem.selectionForeground": white,
        "Menu.selectionBackground": p["sel"], "Menu.selectionForeground": white,
        "List.background": p["field"], "List.selectionBackground": p["sel"], "List.selectionForeground": white,
        "List.selectionInactiveBackground": p["sel_off"],
        "Table.background": p["field"], "Table.selectionBackground": p["sel"], "Table.selectionForeground": white,
        "ToolTip.background": p["tooltip"], "ToolTip.foreground": p["ink"],
        "Notification.background": p["tooltip"], "Notification.borderColor": p["border"],
        "Link.activeForeground": p["link"], "Link.hoverForeground": p["link"], "Link.visitedForeground": p["link"],
        "SearchMatch.startBackground": p["search"], "SearchMatch.endBackground": p["search"],
        "Counter.background": p["sel"], "Counter.foreground": white,
        "Separator.separatorColor": p["border"], "Popup.borderColor": p["frame"],
    }


def theme_json(p: dict) -> str:
    """Return the .theme.json text that points at the matching editor scheme.

    The parent is a New UI theme so the header keeps light icons on the blue bar.
    """
    return json.dumps({
        "name": p["name"], "dark": p["dark"], "author": "Hillside 2001", "parentTheme": p["ui_parent"],
        "editorScheme": f"/themes/{p['id']}.xml", "ui": ui_keys(p),
        "icons": {path: _icon_file(name) for path, name in MAPPING.items()},
    }, indent=2)


def _icon_file(name: str) -> str:
    return "/hillside/icons/" + name.replace("@20", "@20x20") + ".svg"


def _hex(c: str) -> str:
    return c.lstrip("#").lower()


def _attr(parent: ET.Element, name: str, fg=None, bg=None, font=None, effect=None, etype=None):
    value = ET.SubElement(ET.SubElement(parent, "option", name=name), "value")
    for key, val in (("FOREGROUND", fg), ("BACKGROUND", bg), ("FONT_TYPE", font),
                     ("EFFECT_COLOR", effect), ("EFFECT_TYPE", etype)):
        if val is not None:
            ET.SubElement(value, "option", name=key, value=_hex(val) if isinstance(val, str) else str(val))


def scheme_xml(p: dict) -> str:
    """Return the editor color scheme in .icls format."""
    root = ET.Element("scheme", name=p["name"], version="142", parent_scheme=p["parent"])
    colors = ET.SubElement(root, "colors")
    for name, val in {
        "CARET_COLOR": p["caret"], "CARET_ROW_COLOR": p["cur"], "GUTTER_BACKGROUND": p["gutter"],
        "LINE_NUMBERS_COLOR": p["line_num"], "LINE_NUMBER_ON_CARET_ROW_COLOR": p["line_num_cur"],
        "SELECTION_BACKGROUND": p["sel"], "SELECTION_FOREGROUND": "#FFFFFF",
        "INDENT_GUIDE": p["guide"], "SELECTED_INDENT_GUIDE": p["line_num"], "RIGHT_MARGIN_COLOR": p["guide"],
        "TEARLINE_COLOR": p["guide"], "SELECTED_TEARLINE_COLOR": p["line_num"], "METHOD_SEPARATORS_COLOR": p["guide"],
        "WHITESPACES": p["guide"], "CONSOLE_BACKGROUND_KEY": "#000000",
        "ADDED_LINES_COLOR": p["green"], "MODIFIED_LINES_COLOR": "#7BA2E7", "DELETED_LINES_COLOR": p["line_num"],
        "DOCUMENTATION_COLOR": p["tooltip"], "INFORMATION_HINT": p["tooltip"], "QUESTION_HINT": p["tooltip"],
        "LOOKUP_COLOR": p["field"],
    }.items():
        ET.SubElement(colors, "option", name=name, value=_hex(val))

    a = ET.SubElement(root, "attributes")
    _attr(a, "TEXT", fg=p["text"], bg=p["editor"])
    _attr(a, "DEFAULT_KEYWORD", fg=p["k"], font=BOLD)
    _attr(a, "DEFAULT_STRING", fg=p["s"])
    _attr(a, "DEFAULT_VALID_STRING_ESCAPE", fg=p["n"], font=BOLD)
    _attr(a, "DEFAULT_NUMBER", fg=p["n"])
    _attr(a, "DEFAULT_LINE_COMMENT", fg=p["c"], font=ITALIC)
    _attr(a, "DEFAULT_BLOCK_COMMENT", fg=p["c"], font=ITALIC)
    _attr(a, "DEFAULT_DOC_COMMENT", fg=p["d"], font=ITALIC)
    _attr(a, "DEFAULT_METADATA", fg=p["at"])
    _attr(a, "DEFAULT_PREDEFINED_SYMBOL", fg=p["b"])
    _attr(a, "DEFAULT_FUNCTION_DECLARATION", fg=p["fn"], font=BOLD)
    _attr(a, "DEFAULT_CLASS_NAME", fg=p["cl"], font=BOLD)
    _attr(a, "DEFAULT_IDENTIFIER", fg=p["text"])
    _attr(a, "DEFAULT_CONSTANT", fg=p["n"])
    _attr(a, "PY.KEYWORD", fg=p["k"], font=BOLD)
    _attr(a, "PY.DOC_COMMENT", fg=p["d"], font=ITALIC)
    _attr(a, "PY.DECORATOR", fg=p["at"])
    _attr(a, "PY.BUILTIN_NAME", fg=p["b"])
    _attr(a, "PY.SELF_PARAMETER", fg=p["sf"], font=ITALIC)
    _attr(a, "PY.FUNC_DEFINITION", fg=p["fn"], font=BOLD)
    _attr(a, "PY.CLASS_DEFINITION", fg=p["cl"], font=BOLD)
    _attr(a, "PY.PREDEFINED_DEFINITION", fg=p["fn"], font=BOLD)
    _attr(a, "PY.PREDEFINED_USAGE", fg=p["b"])
    _attr(a, "PY.KEYWORD_ARGUMENT", fg=p["sf"])
    _attr(a, "CONSOLE_NORMAL_OUTPUT", fg="#C0C0C0")
    _attr(a, "CONSOLE_ERROR_OUTPUT", fg="#FF6B4A")
    _attr(a, "CONSOLE_SYSTEM_OUTPUT", fg="#8FB4FF")
    _attr(a, "CONSOLE_USER_INPUT", fg="#2FD12F")
    _attr(a, "BREAKPOINT_ATTRIBUTES", bg=p["bp"])
    _attr(a, "EXECUTIONPOINT_ATTRIBUTES", fg="#FFFFFF", bg=p["sel"])
    _attr(a, "ERRORS_ATTRIBUTES", effect=p["red"], etype=WAVE)
    _attr(a, "WARNING_ATTRIBUTES", effect="#E8B800", etype=WAVE)
    _attr(a, "TYPO", effect=p["green"], etype=WAVE)
    _attr(a, "SEARCH_RESULT_ATTRIBUTES", bg=p["search"])
    _attr(a, "TEXT_SEARCH_RESULT_ATTRIBUTES", bg=p["search"])
    _attr(a, "IDENTIFIER_UNDER_CARET_ATTRIBUTES", bg=p["under_caret"])
    _attr(a, "WRITE_IDENTIFIER_UNDER_CARET_ATTRIBUTES", bg=p["write_caret"])
    _attr(a, "MATCHED_BRACE_ATTRIBUTES", bg=p["under_caret"], font=BOLD)
    _attr(a, "HYPERLINK_ATTRIBUTES", fg=p["link"], effect=p["link"], etype=1)
    _attr(a, "TODO_DEFAULT_ATTRIBUTES", fg=p["gold"] if p["dark"] else p["n"], font=BOLD | ITALIC)
    return minidom.parseString(ET.tostring(root)).toprettyxml(indent="  ")


PLUGIN_XML = f"""<idea-plugin>
  <id>com.hillside2001.theme</id>
  <name>Hillside 2001</name>
  <version>{VERSION}</version>
  <vendor>Hillside 2001</vendor>
  <description>Retro early 2000s desktop theme: blue window chrome, beige dialogs, a crisp white editor and chunky icons that change with folder and file names, plus a Night variant with a midnight navy editor and a gold caret.</description>
  <idea-version since-build="251"/>
  <depends>com.intellij.modules.platform</depends>
  <extensions defaultExtensionNs="com.intellij">
    <themeProvider id="hillside-2001-day" path="/themes/{DAY['id']}.theme.json"/>
    <iconProvider implementation="hillside.HillsideIcons" order="first"/>
    <fileIconProvider implementation="hillside.HillsideIcons" order="first"/>
    <themeProvider id="hillside-2001-night" path="/themes/{NIGHT['id']}.theme.json"/>
  </extensions>
</idea-plugin>
"""


JAVA = """package hillside;

import com.intellij.ide.FileIconProvider;
import com.intellij.ide.IconProvider;
import com.intellij.openapi.project.DumbAware;
import com.intellij.openapi.project.Project;
import com.intellij.openapi.util.IconLoader;
import com.intellij.openapi.vfs.VirtualFile;
import com.intellij.psi.PsiDirectory;
import com.intellij.psi.PsiElement;
import com.intellij.psi.PsiFile;
import java.util.HashMap;
import java.util.Locale;
import java.util.Map;
import javax.swing.Icon;

// Picks a Hillside icon from a folder or file name. Generated by build_plugin.py, do not edit.
public final class HillsideIcons extends IconProvider implements FileIconProvider, DumbAware {
  private static final Map<String, String> DIRS = new HashMap<>();
  private static final Map<String, String> FILES = new HashMap<>();

  static {
%s
  }

  static Icon forName(String name, boolean dir) {
    String n = name.toLowerCase(Locale.ROOT);
    String icon = (dir ? DIRS : FILES).get(n);
    if (icon == null && !dir) {
      int dot = n.lastIndexOf('.');
      if (dot >= 0) icon = FILES.get(n.substring(dot));
    }
    return icon == null ? null : IconLoader.getIcon("/hillside/icons/" + icon + ".svg", HillsideIcons.class);
  }

  @Override
  public Icon getIcon(PsiElement element, int flags) {
    if (element instanceof PsiDirectory d) return forName(d.getName(), true);
    if (element instanceof PsiFile f) return forName(f.getName(), false);
    return null;
  }

  @Override
  public Icon getIcon(VirtualFile file, int flags, Project project) {
    return forName(file.getName(), file.isDirectory());
  }
}
"""


def compile_provider() -> Path:
    """Generate and compile the name based icon provider, returning the classes dir.

    Compiles against the newest installed PyCharm, which must be in Program Files.
    """
    libs = sorted(glob.glob("C:/Program Files/JetBrains/PyCharm*/lib"))
    if not libs:
        raise SystemExit("PyCharm not found under C:/Program Files/JetBrains")
    puts = [f'    DIRS.put("{n}", "folder_{b}");' for b, names in FOLDERS.items() for n in names.split()]
    puts += [f'    FILES.put("{n}", "{i}");' for i, names in FILES.items() for n in names.split()]
    src = OUT / "java" / "hillside" / "HillsideIcons.java"
    src.parent.mkdir(parents=True, exist_ok=True)
    src.write_text(JAVA % "\n".join(puts), encoding="utf-8")
    classes = OUT / "classes"
    subprocess.run(["javac", "--release", "21", "-nowarn", "-cp", libs[-1] + "/*", "-d", str(classes), str(src)], check=True)
    return classes


def build() -> Path:
    """Write the plugin jar and standalone schemes, returning the jar path."""
    OUT.mkdir(exist_ok=True)
    jar = OUT / "Hillside2001.jar"
    with zipfile.ZipFile(jar, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("META-INF/plugin.xml", PLUGIN_XML)
        for p in (DAY, NIGHT):
            scheme = scheme_xml(p)
            z.writestr(f"themes/{p['id']}.theme.json", theme_json(p))
            z.writestr(f"themes/{p['id']}.xml", scheme)
            (OUT / f"{p['id']}.icls").write_text(scheme, encoding="utf-8")
        classes = compile_provider()
        for cls in classes.rglob("*.class"):
            z.write(cls, cls.relative_to(classes).as_posix())
        for name in sorted(set(MAPPING.values()) | set(ICONS)):
            z.writestr(_icon_file(name).lstrip("/"), svg(name))
    return jar


def _self_check(jar: Path) -> None:
    with zipfile.ZipFile(jar) as z:
        names = set(z.namelist())
        ET.fromstring(z.read("META-INF/plugin.xml"))
        for p in (DAY, NIGHT):
            theme = json.loads(z.read(f"themes/{p['id']}.theme.json"))
            assert theme["editorScheme"].lstrip("/") in names, theme["editorScheme"]
            scheme = ET.fromstring(z.read(f"themes/{p['id']}.xml"))
            assert scheme.get("name") == p["name"]
            assert DAY.keys() == p.keys()
        assert "hillside/HillsideIcons.class" in names
        for icon in {f"folder_{b}" for b in FOLDERS} | set(FILES):
            assert f"hillside/icons/{icon}.svg" in names, icon
        for p in (DAY, NIGHT):
            theme = json.loads(z.read(f"themes/{p['id']}.theme.json"))
            for target in theme["icons"].values():
                ET.fromstring(z.read(target.lstrip("/")))


if __name__ == "__main__":
    out = build()
    _self_check(out)
    print(f"built {out} ({out.stat().st_size} bytes)")
