# Interfaz Android: pantalla completa y comodidad táctil (launcher).

init -200 python:
    MS_W = 800
    if renpy.android:
        if persistent.theme is None:
            persistent.theme = "dark"
        try:
            from jnius import autoclass
            _m = autoclass("org.renpy.android.PythonSDLActivity").mActivity.getResources().getDisplayMetrics()
            _w, _h = _m.widthPixels, _m.heightPixels
            MS_W = max(800, int(round(600.0 * max(_w, _h) / min(_w, _h))))
        except Exception:
            pass

init 2 python:
    MS_BTN = "#23252c" if persistent.theme == "dark" else "#ececec"

# Zonas táctiles y márgenes para todas las pantallas.
init offset = 1

style l_root:
    xpadding 36
style l_button:
    ypadding 5
style l_list:
    ypadding 9

style m_btn is default:
    background "#88888833"
    hover_background "#d86b45"
    xfill True
    ysize 62
    padding (18, 6)

style m_btn_text is default:
    size 23
    color TEXT
    yalign 0.5

screen front_page():
    add BACKGROUND

    hbox:
        xpos 36
        ypos 16
        spacing 24

        vbox:
            xsize 270
            spacing 8
            text _("PROJECTS:") size 30 color TEXT
            textbutton _("refresh") style "m_btn" text_style "m_btn_text" action project.Rescan()
            frame:
                style_group "l"
                background None
                padding (0, 0)
                ysize 290
                side "c":
                    viewport:
                        draggable True
                        mousewheel True
                        use front_page_project_list
            textbutton _("+ Create New Project") style "m_btn" text_style "m_btn_text" action Jump("new_project")

        vbox:
            xsize (config.screen_width - 366)
            spacing 10
            $ p = project.current
            $ half = (config.screen_width - 376) // 2

            if p is not None:
                text "[p.display_name!q]" size 30 color TEXT yoffset 6

                null height 6

                hbox:
                    spacing 6
                    for name in ["script.rpy", "options.rpy", "gui.rpy", "screens.rpy"]:
                        if p.exists("game/" + name):
                            textbutton name:
                                style "m_btn"
                                text_style "m_btn_text"
                                xfill False
                                ysize 54
                                padding (10, 6)
                                text_size 19
                                alt "Edit " + name
                                action Function(_ms_view_file, _ms_os.path.join(p.path, "game", name))

                grid 2 4:
                    spacing 10
                    for label, act in [
                            (_("Navigate Script"), Jump("navigation")),
                            (_("Check Script (Lint)"), Call("lint")),
                            (_("Change/Update GUI"), Jump("change_gui" if p.exists("game/gui.rpy") else "choose_theme")),
                            (_("Force Recompile"), Jump("force_recompile")),
                            (_("Delete Persistent"), Jump("rmpersistent")),
                            (_("Generate Translations"), Jump("translate")),
                            (_("Extract Dialogue"), Jump("extract_dialogue")),
                            (_("All script files"), editor.EditAll())]:
                        textbutton label:
                            style "m_btn"
                            text_style "m_btn_text"
                            xsize half
                            action act

                textbutton _("Launch Project"):
                    style "m_btn"
                    text_style "m_btn_text"
                    background "#d86b45"
                    hover_background "#e8845f"
                    ysize 76
                    text_size 32
                    text_xalign 0.5
                    action mobile_launch_action()

