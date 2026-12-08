import sublime
import sublime_plugin


class AutoRevealInSideBar(sublime_plugin.EventListener):
    def on_activated_async(self, view):
        window = view.window()
        if window and view.file_name() and not view.settings().get("is_widget"):
             window.run_command("reveal_in_side_bar")
