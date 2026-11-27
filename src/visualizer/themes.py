GRAY_GRADIENT = [
    "#111111",
    "#161616",
    "#1C1C1C",
    "#232323",
    "#2A2A2A",
    "#323232",
    "#3A3A3A",
    "#434343",
    "#4C4C4C",
    "#565656",
    "#606060",
    "#6A6A6A",
    "#757575",
    "#808080",
    "#8A8A8A",
    "#959595",
    "#A0A0A0",
    "#ABABAB",
    "#B6B6B6",
    "#C1C1C1",
    "#CCCCCC",
    "#D2D2D2",
    "#D8D8D8",
    "#DEDEDE",
    "#E3E3E3",
    "#E8E8E8",
    "#EDEDED",
    "#F2F2F2",
    "#F6F6F6",
    "#FAFAFA",
]

PINK_GRADIENT = [
    "#1F0010",  # Night Plum Pink
    "#3D0021",  # Dark Velvet Wine
    "#5C0032",  # Deep Burgundy Pink
    "#7A0043",  # Blackberry Rose
    "#990054",  # Cabernet Pink
    "#A8006D",  # Deep Plum Pink
    "#B80085",  # Dark Fuchsia
    "#C71585",  # Medium Violet Red
    "#D81B60",  # Deep Raspberry Pink
    "#E91E63",  # Material Pink
    "#F50057",  # Vivid Cerise
    "#ED2577",  # Bright Magenta-Pink
    "#FF007F",  # Rose Pink
    "#FF1493",  # Deep Pink
    "#FC0FC0",  # Shocking Pink
    "#FF4081",  # Neon Accent Pink
    "#E066A6",  # Muted Antique Rose
    "#F06292",  # Bubblegum Pink
    "#FF69B4",  # Hot Pink
    "#FF80AB",  # Bright Pastel Pink
    "#FF8DA1",  # Soft Salmon Pink
    "#FFA6C9",  # Carnation Pink
    "#FFB6C1",  # Light Pink
    "#FFC0CB",  # Standard Pink
    "#FBC4D4",  # Baby Pink
    "#F7CAD0",  # Soft Rose Pink
    "#FFCAD4",  # Peach Blossom Pink
    "#FFE5EC",  # Ultra Light Blush
    "#FFF0F5",  # Lavender Blush
    "#FFF5F7",  # Sheer Shell Pink
]

BLUE_GRADIENT = [
    "#000022",  # Midnight Black Blue
    "#000044",  # Very Dark Navy
    "#000066",  # Dark Navy Blue
    "#000080",  # Navy Blue
    "#00118A",  # Deep Royal Blue
    "#002FA7",  # International Klein Blue
    "#0000FF",  # Pure Blue / Electric Blue
    "#1D4ED8",  # Tailwind Blue 700
    "#2563EB",  # Tailwind Blue 600
    "#1E90FF",  # Dodger Blue
    "#3B82F6",  # Tailwind Blue 500
    "#008080",  # Teal Blue
    "#008B8B",  # Dark Cyan
    "#0099FF",  # Vivid Sky Blue
    "#00A2E8",  # Digital Cyan
    "#00BFFF",  # Deep Sky Blue
    "#00C4FF",  # Bright Electric Cyan
    "#00FFFF",  # Aqua / Cyan
    "#4D96FF",  # Bright Pastel Blue
    "#60A5FA",  # Tailwind Blue 400
    "#87CEEB",  # Sky Blue
    "#93C5FD",  # Tailwind Blue 300
    "#A8E6CF",  # Pale Mint Blue
    "#B0E0E6",  # Powder Blue
    "#ADD8E6",  # Light Blue
    "#BFDBFE",  # Tailwind Blue 200
    "#DBEAFE",  # Tailwind Blue 100
    "#E0FFFF",  # Light Cyan / Pale Aqua
    "#E6F2FF",  # Ice Blue
    "#F0F8FF",  # Alice Blue
]

ORANGE_GRADIENT = [
    "#261401",
    "#2D1802",
    "#351B02",
    "#3C1F03",
    "#442303",
    "#4B2703",
    "#532B04",
    "#5A2F04",
    "#623304",
    "#693705",
    "#703B05",
    "#783F06",
    "#7F4306",
    "#874706",
    "#8E4B07",
    "#964E07",
    "#9D5207",
    "#A55608",
    "#AC5A08",
    "#B45E09",
    "#BB6209",
    "#C36609",
    "#CA6A0A",
    "#D26E0A",
    "#D9720A",
    "#E1760B",
    "#E87A0B",
    "#F07E0C",
    "#F7810C",
    "#FF850C",
]

YELLOW_GRADIENT = [
    "#3A2F03",
    "#483B04",
    "#564704",
    "#645304",
    "#735F04",
    "#816C04",
    "#8F7804",
    "#9E8504",
    "#AD9304",
    "#BBA004",
    "#CAAE03",
    "#D9BC03",
    "#E8CA02",
    "#F7D901",
    "#FFE109",
    "#FFE417",
    "#FEE726",
    "#FDE935",
    "#FDEB44",
    "#FCED53",
    "#FCEF62",
    "#FCF170",
    "#FCF27F",
    "#FCF48D",
    "#FCF69C",
    "#FCF7AA",
    "#FCF9B8",
    "#FCFAC6",
    "#FDFBD4",
    "#FDFDE2",
]

type GRADIENT_LIST = list[str]

themes: dict[str, GRADIENT_LIST] = {
    "gray": GRAY_GRADIENT,
    "pink": PINK_GRADIENT,
    "blue": BLUE_GRADIENT,
    "orange": ORANGE_GRADIENT,
    "yellow": YELLOW_GRADIENT,
}
