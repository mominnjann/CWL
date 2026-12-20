import configparser # For .desktop Configuration
import os
import re
import urllib.request # For Parsing
from pathlib import Path # Path Library
from urllib.parse import urlparse  #For Url Parsing

# Function to Create App

def create_app(app_name=None, website_url=None):
        
    # Defining and Creating folders for the .desktop file and website icons
    target_folder = Path.home() / ".local" / "share" / "applications"
    icon_folder = Path.home() / ".local" / "share" / "icons" / "web_app_icons"

    target_folder.mkdir(parents=True , exist_ok=True) #create folder if missing
    icon_folder.mkdir(parents=True, exist_ok =True)

    # Gathering App name and Website url from User
    if app_name is None:
        app_name = input("Enter web app name: ").strip()
    if website_url is None:
        website_url = input("Enter website url (e.g: https://github.com) : ").strip()

    # Ensuring Website Url has https://

    if website_url and not website_url.startswith(("http://", "https://")):
        website_url = "https://" + website_url

    # Creating a safe file_name[file name conventions] which matches its app name
    safe_filename = re.sub(r'[^a-zA-Z0-9_-]','', app_name.replace(' ', '_')).lower()
    if not safe_filename:
        safe_filename = "web_app"
    file_path = target_folder / f"{safe_filename}.desktop"

    # Downloading Website icon(favicon) to icon_folder to use it as app icon
    saved_icon_path = ""
    if website_url:
        domain = urlparse(website_url).netloc
        base = "https://www.google.com/s2/favicons"
        favicon_api_url = f"{base}?domain={domain}&sz=128"
        local_icon_file = icon_folder / f"{safe_filename}.png"

        try:
            urllib.request.urlretrieve(favicon_api_url, local_icon_file)
            saved_icon_path = str(local_icon_file)
            print(f"Download website icon to : {saved_icon_path}")
        except Exception as e:
            print(f"Could not download icon ({e}). Creating shortcut without an icon. ")

    # Poulating .desktop Extension using configparser

    config = configparser.ConfigParser(interpolation=None)
    config.optionxform = str

    config['Desktop Entry'] = {
            'Version' : '1.0',
            'Type' : 'Application',
            'Name' : app_name if app_name else "Web App",
            'Exec' : f"firefox --new-window {website_url}",
            'StartupNotify' : 'true',
            'Categories' : 'Network;WebBrowser;',
            'Terminal' : 'false',
        }
    if saved_icon_path:
        config['Desktop Entry']['Icon'] = saved_icon_path

    with open(file_path, 'w', encoding='utf-8') as f:
        config.write(f, space_around_delimiters=False)

    # Making file executable
    os.chmod(file_path, 0o755)

    print(f"\nSuccessfully Created Web App launcher at : {file_path}")

def list_apps():
    target_folder = Path.home() / ".local" / "share" / "applications"

    if not target_folder.exists():
        print("No Application Found.")
        return
    apps = sorted(target_folder.glob("*.desktop"))
    if not apps:
        print("No Application Found.")
        return

    print("\nInstalled Desktop Applications:\n")

    for app in apps:
        print(f"- {app.stem}")

def delete_app(app_name):
    target_folder = Path.home() / ".local" / "share" / "applications"
    safe_filename = re.sub(r'[^a-zA-Z0-9_-]','', app_name.replace(' ', '_')).lower()
    file_path = target_folder / f"{safe_filename}.desktop"

    if file_path.exists():
        file_path.unlink()
        print(f"Successfully Deleted: {app_name}")
    else:
        print(f"Application not found : {app_name}")

def interactive_mode():
    create_app()

# Inittializing

if __name__ == "__main__":
    interactive_mode()

