# importing the needed library
import gi

from gi.repository import Gtk, Adw, GUdev

#Requirement for the specific versions needed for this program
gi.require_version( 'Gtk', '4.0' )
gi.require_version( 'Adw', '1' )
gi.require_version( 'GUdev', '1.0 ')

#making the app
class alien_GUI ( Adw.Application ):

    #######################################################################################################

    #######################################################################################################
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
    ######################################################################################################

    ######################################################################################################
    #Home Page where you can see an Overview of everything
    def home_main ( app ):

        home_page = Adw.PreferencesPage()
        #####################################################
        # Stealth Mode
        stealth_mode = Adw.PreferencesGroup()
        stealth_mode.set_title("Quiet Mode")
        home_page.add(stealth_mode)


        # Adds Stealth Mode to the Home page
        button_quiet = Gtk.Button(label="Stealth Mode")
        button_quiet.connect("clicked", app.stealth_clicked)
        stealth_mode.add(button_quiet)
        #####################################################
        # Profiles
        Profiles = Adw.PreferencesGroup()
        Profiles.set_title("Profiles")
        home_page.add(Profiles)

        button_profiles = Gtk.Box( orientation = Gtk.Orientation.HORIZONTAL, spacing = 12 )
        button_profiles.set_homogeneous( True )
        button_profiles.set_halign(Gtk.Align.CENTER)

        battery = Gtk.ToggleButton( label = "Battery" )
        battery.connect( "clicked", app.thermal_profiles, "battery" )
        button_profiles.append( battery )

        normal = Gtk.ToggleButton( label = "Normal", group = battery )
        normal.connect( "clicked", app.thermal_profiles, "normal" )
        button_profiles.append( normal )

        performance = Gtk.ToggleButton( label = "Performance", group = battery )
        performance.connect( "clicked", app.thermal_profiles, "performance" )
        button_profiles.append( performance )

        g_mode = Gtk.ToggleButton( label = "G-Mode", group = battery )
        g_mode.connect( "clicked", app.thermal_profiles, "g-mode" )
        button_profiles.append( g_mode )

        Profiles.add(button_profiles)


        #####################################################
        # Illustration
        Illustration = Adw.PreferencesGroup()
        Illustration.set_title("Illustration")
        home_page.add(Illustration)

        box_pictures = Gtk.Box( orientation = Gtk.Orientation.HORIZONTAL, spacing = 12 )
        box_pictures.set_homogeneous( True )

        front = Gtk.Picture.new_for_filename( "images/laptop_front.png" )
        front.set_size_request( -1, 280 )
        box_pictures.append( front )

        back = Gtk.Picture.new_for_filename( "images/laptop_back.png" )
        back.set_size_request( -1, 280 )
        box_pictures.append( back )

        Illustration.add(box_pictures)

        return home_page

    def stealth_clicked ( app, button ):

        return

    def thermal_profiles ( app , button, name ):

        print("Profile: ", name )
        return
    
    #############################################################################################
    
    #############################################################################################
    #Thermals page where you can set the fan speed and the thermal profiles
    def thermals_main ( app ):

        thermals_page = Adw.PreferencesPage()

        return thermals_page
    #############################################################################################

    #############################################################################################
    #Lights page to set the alienfx lighting
    def lights_main ( app ):

        lights_page = Adw.PreferencesPage()

        return lights_page


    #############################################################################################

    ############################################################################################# 
        

alien_GUI(application_id = "aw.libre").run()