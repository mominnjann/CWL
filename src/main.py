import configparser # For .desktop Configuration
import os
import re
import urllib.request # For Parsing
from pathlib import Path # Path Library
from urllib.parse import urlparse  #For Url Parsing
import shutil # For Finding Chromium

# Function to Create App

def create_app(app_name=None, website_url=None):

    # Defining and Creating folders for the .desktop file and website icons
    target_folder = Path.home() / ".local" / "share" / "applications"
    icon_folder = Path.home() / ".local" / "share" / "icons" / "web_app_icons"
    profile_folder = Path.home() / ".local" / "share" / "cwl" / "profiles"

    target_folder.mkdir(parents=True, exist_ok=True) #create folder if missing
    icon_folder.mkdir(parents=True, exist_ok=True)
    profile_folder.mkdir(parents=True, exist_ok=True)

    # Gathering App name and Website url from User
    if app_name is None:
        app_name = input("Enter web app name: ").strip()
    if website_url is None:
        website_url = input("Enter website url (e.g: https://github.com) : ").strip()

    # Ensuring Website Url has https://

    if website_url and not website_url.startswith(("http://", "https://")):
        website_url = "https://" + website_url

    # Validating Website URL

    parsed_url = urlparse(website_url)

    if not parsed_url.scheme or not parsed_url.netloc:
        print("Invalid Website URL.")
        return

    # Creating a safe file_name[file name conventions] which matches its app name
    safe_filename = re.sub(r'[^a-zA-Z0-9_-]', '', app_name.replace(' ', '_')).lower()
    if not safe_filename:
        safe_filename = "web_app"

    # Chromium names app windows "chrome-<host>_<path>-<profile>" (the --class flag is ignored in --app mode)
    wm_class = f"chrome-{parsed_url.hostname}_{parsed_url.path or '/'}".replace("/", "_") + "-Default"
    file_path = target_folder / f"{safe_filename}.desktop"

    # Creating a dedicated Chromium profile for each Web App
    app_profile = profile_folder / safe_filename
    app_profile.mkdir(parents=True, exist_ok=True)

    # Setting profile permissions
    os.chmod(app_profile, 0o700)

    # Extension that keeps links in the same window (target="_blank" links would otherwise open in normal Chrome)
    ext_folder = app_profile / "cwl_extension"
    ext_folder.mkdir(parents=True, exist_ok=True)
    (ext_folder / "manifest.json").write_text(
        '{"manifest_version":3,"name":"CWL Same Window","version":"1.1",'
        '"content_scripts":['
        '{"matches":["http://*/*","https://*/*"],"js":["content.js"],"all_frames":true,"run_at":"document_start"},'
        '{"matches":["http://*/*","https://*/*"],"js":["inject.js"],"all_frames":true,"run_at":"document_start","world":"MAIN"}'
        ']}',
        encoding='utf-8'
    )
    (ext_folder / "content.js").write_text(
        'document.addEventListener("click", function (e) {\n'
        '  if (e.button !== 0 || e.ctrlKey || e.shiftKey || e.metaKey || e.altKey) return;\n'
        '  var a = e.target.closest && e.target.closest("a[target=_blank]");\n'
        '  if (a) a.target = "_self";\n'
        '}, true);\n',
        encoding='utf-8'
    )
    (ext_folder / "inject.js").write_text(
        '(function () {\n'
        '  var orig = window.open;\n'
        '  window.open = function (url, target, features) {\n'
        '    if (url && !features) {\n'
        '      try {\n'
        '        var u = new URL(url, location.href);\n'
        '        if (u.protocol === "http:" || u.protocol === "https:") { location.href = u.href; return window; }\n'
        '      } catch (err) {}\n'
        '    }\n'
        '    return orig.apply(this, arguments);\n'
        '  };\n'
        '  var aClick = HTMLAnchorElement.prototype.click;\n'
        '  HTMLAnchorElement.prototype.click = function () {\n'
        '    if (this.target && this.target !== "_self") this.target = "_self";\n'
        '    return aClick.apply(this, arguments);\n'
        '  };\n'
        '  var fSubmit = HTMLFormElement.prototype.submit;\n'
        '  HTMLFormElement.prototype.submit = function () {\n'
        '    if (this.target && this.target !== "_self") this.target = "_self";\n'
        '    return fSubmit.apply(this, arguments);\n'
        '  };\n'
        '})();\n',
        encoding='utf-8'
    )

    # Finding Chromium executable
    chromium_path = shutil.which("google-chrome-stable") or shutil.which("google-chrome") or shutil.which("chromium")

    if not chromium_path:
        chromium_path = "/snap/bin/chromium"

    if not Path(chromium_path).exists():
        print("Chromium is not installed. Please install Chromium first.")
        return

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
            print(f"Could not download icon ({e}). Creating shortcut without an icon.")

    # Populating .desktop Extension using configparser

    config = configparser.ConfigParser(interpolation=None)
    config.optionxform = str

    config['Desktop Entry'] = {
            'Version': '1.0',
            'Type': 'Application',
            'Name': app_name if app_name else "Web App",
            'Exec': f'"{chromium_path}" --no-first-run --no-default-browser-check --disable-features=DisableLoadExtensionCommandLineSwitch --load-extension="{ext_folder}" --app="{website_url}" --user-data-dir="{app_profile}"',
            'StartupNotify': 'true',
            'Categories': 'Network;WebBrowser;',
            'Terminal': 'false',
            'StartupWMClass': wm_class,
            'X-GNOME-UsesNotifications': 'true',
        }

    if saved_icon_path:
        config['Desktop Entry']['Icon'] = saved_icon_path

    with open(file_path, 'w', encoding='utf-8') as f:
        config.write(f, space_around_delimiters=False)

    # Making file executable
    os.chmod(file_path, 0o755)

    print(f"\nSuccessfully Created Web App launcher at : {file_path}")
    print(f"Chromium Profile: {app_profile}")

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
    safe_filename = re.sub(r'[^a-zA-Z0-9_-]', '', app_name.replace(' ', '_')).lower()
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