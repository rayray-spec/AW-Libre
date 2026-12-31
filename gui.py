# importing the needed library
import gi

from gi.repository import Gtk, Adw

#Requirement for the specific versions needed for this program
gi.require_version('Gtk', '4.0')
gi.require_version('Adw', '1')

#making the app
class alien_GUI ( Adw.Application ):
    def do_activate ( app ):
        window = Gtk.ApplicationWindow(application=app)
        window.set_title("AW-Libre")
        window.set_default_size(900,600)

        app.stack = Gtk.Stack()
        app.stack.add_titled( app.home_main() , "Home", "Home")
        app.stack.add_titled( app.lights_main() , "AlienFX", "AlienFX")
        app.stack.add_titled( app.thermals_main() , "Thermals", "Thermals")

        Tabs = Gtk.StackSwitcher(stack=app.stack)
        header = Adw.HeaderBar()
        header.set_title_widget(Tabs)
        window.set_titlebar(header)
        window.set_child(app.stack)

        window.present()

    #Home Page where you can see an Overview of everything
    def home_main(app):
        home_page = Adw.PreferencesPage()
        button = Gtk.
        return home_page

    #Thermals page where you can set the fan speed and the thermal profiles
    def thermals_main(app):
        thermals_page = Adw.PreferencesPage()
        return thermals_page

    #Lights page to set the alienfx lighting
    def lights_main(app):
        lights_page = Adw.PreferencesPage()
        return lights_page
        
        

alien_GUI(application_id = "aw.libre").run()