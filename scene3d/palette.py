"""Renk paleti (Blender'siz). Adlar Ingilizce: Claude senaryosu ve meta etiketleri bu adlari kullanir."""

# oyuncak renkleri (sRGB hex)
COLORS = {
    "red": "#FF3B4E",
    "blue": "#2F7BFF",
    "green": "#22D06A",
    "yellow": "#FFC83A",
    "orange": "#FF8A1F",
    "purple": "#9B5CFF",
    "pink": "#FF6FB5",
}

# fon gecisleri (zemin -> orta -> ust); test 2'de pembe-mor dogrulandi
BACKDROPS = {
    "pink_purple": ("#FF9FE0", "#E85BD0", "#7A3CFF"),
    "sky_blue": ("#A8E6FF", "#5CC2FF", "#3B6BFF"),
    "mint_teal": ("#B5F5DC", "#4FD6B0", "#1E9BB0"),
    "peach_orange": ("#FFD9B0", "#FF9E6B", "#FF5E7A"),
}
# fonla karismasin diye kap/nesne renginden cikarilacaklar
BACKDROP_CLASH = {
    "pink_purple": {"pink", "purple", "red"},     # 12-15: pembe fonda kirmizi mercana kayiyor (sort_boxes 1004)
    "sky_blue": {"blue"},
    "mint_teal": {"green"},
    "peach_orange": {"orange"},
}
# ayni sahnede yan yana olunca cocuk icin ayirt etmesi zor renk ciftleri (renk siralama/eslestirme turleri)
# 12-15: sort_boxes tohum 2'de kirmizi + pembe kap yan yana, ayrim zayif
CLOSE_PAIRS = ({"red", "pink"},)


def distinct(colors):
    """Renk kumesinde CLOSE_PAIRS ciftlerinden hicbiri yoksa True."""
    s = set(colors)
    return not any(p <= s for p in CLOSE_PAIRS)


def lin(hexstr):
    """sRGB hex -> dogrusal RGBA (Blender dugumleri dogrusal ister)."""
    h = hexstr.lstrip("#")
    out = []
    for i in (0, 2, 4):
        c = int(h[i:i + 2], 16) / 255
        out.append(c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4)
    return (out[0], out[1], out[2], 1.0)
