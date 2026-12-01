import sys
import winreg
import ctypes
import ctypes.wintypes as wt
from tkinter import Tk, filedialog

SPI_SETDESKWALLPAPER = 20
SPIF_UPDATEINIFILE   = 0x01
SPIF_SENDCHANGE      = 0x02

def set_wallpaper(path: str, style: str = "fill"):
    # WallpaperStyle: 10 - заполнение, 6 - по размеру, 2 - растянуть,
    # 0 (TileWallpaper=0) - по центру, 0 (TileWallpaper=1) - замостить
    styles = {
        "fill":    (0, 10),
        "fit":     (0, 6),
        "stretch": (0, 2),
        "center":  (0, 0),
        "tile":    (1, 0),
    }
    tile, wp_style = styles.get(style, (0, 10))

    with winreg.OpenKey(winreg.HKEY_CURRENT_USER,
                        r"Control Panel\Desktop",
                        0, winreg.KEY_SET_VALUE) as key:
        winreg.SetValueEx(key, "TileWallpaper",  0, winreg.REG_SZ, str(tile))
        winreg.SetValueEx(key, "WallpaperStyle", 0, winreg.REG_SZ, str(wp_style))

    ok = ctypes.windll.user32.SystemParametersInfoW(
        SPI_SETDESKWALLPAPER, 0, path,
        SPIF_UPDATEINIFILE | SPIF_SENDCHANGE)
    if not ok:
        raise OSError("SystemParametersInfo не смог")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        path = sys.argv[1]
    else:
        root = Tk()
        root.withdraw()
        path = filedialog.askopenfilename(
            title="Select wallpapers",
            filetypes=[("Pics", "*.jpg *.jpeg *.png *.bmp *.gif")])
    if path:
        set_wallpaper(path)
        print("Готово:", path)
