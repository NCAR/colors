"""
Test the Palette class
"""

import yaml
from hashlib import sha256
from base64 import b64encode
from colors import Palette


def test_palette_interpolate() -> None:
    """
    Test the Palette's interpolate functions
    """
    # expected number of palettes available
    assert 98 == len(Palette.PALETTES)

    # constants
    palette_name: str = 'autumn-inv'
    int_40: list[int] = [255, 232, 0]
    hex_31: str = '#f3ff00'
    hex_90: str = '#ff2300'
    yaml_hex_sha256: str = 'QgsurJaZO0l0JHJrGgTLsXwQEOi6eOxiSWadsNqcxb4='
    yaml_int_sha256: str = 'zArPLX2Ynewy7npDBEEZ/TkCt2kjj1lb03AJA+s58D0='
    yaml_float_sha256: str = 'KaL7Mke4XK2uuhv3u8KUzLj/x+Jp75XbcObAS5eGETY='

    # create a sample palette
    p = Palette(palette_name).interpolate(100)

    # check number of colors
    assert 100 == len(p.color_values) == p.n_colors

    # test interpolate and check color values
    assert int_40 == p.color_values[40]
    assert hex_31 == p.int_to_hex(p.color_values[31])
    assert hex_90 == p.hex_colors[90]

    # check the hex YAML output
    yaml_hex: str = p.yaml_hex
    hex_dict: dict = yaml.safe_load(yaml_hex)
    assert palette_name in hex_dict
    yaml_hex_chksum = b64encode(sha256(yaml_hex.encode()).digest()).decode()
    assert yaml_hex_sha256 == yaml_hex_chksum

    # check the int YAML output
    yaml_int: str = p.yaml_int
    int_dict: dict = yaml.safe_load(yaml_int)
    assert palette_name in int_dict
    yaml_int_chksum = b64encode(sha256(yaml_int.encode()).digest()).decode()
    assert yaml_int_sha256 == yaml_int_chksum

    # check the float YAML output
    yaml_float: str = p.yaml_float
    float_dict: dict = yaml.safe_load(yaml_float)
    assert palette_name in float_dict
    yaml_float_chksum = b64encode(sha256(yaml_float.encode()).digest()).decode()
    assert yaml_float_sha256 == yaml_float_chksum


def test_renamed_palettes_keep_old_names() -> None:
    """
    Palettes renamed to the formal convention are still found by their former names
    """
    renames: dict[str, str] = {
        't2_colorbar': 'T_surface_1000',
        't2_lowmid': 'T_925_850_700',
        't2_colorbar_lt700': 'T_500_300_250_100',
        'td2_colorbar': 'TD_surface',
        'rh_sfc': 'RH_surface_1000',
        'rh_aloft': 'RH_925_850_700_500_300_250_100',
        'vert_vel': 'Vert_Vel_all',
        'cloud_cover': 'Cloud_cover_low_mid_high',
        'ws_lt700': 'WS_surface_1000_925_850',
        'ws_250': 'WS_300_250_100',
        'cape': 'CAPE',
        'precip_accum': 'Precip_accum',
    }
    for old, new in renames.items():
        assert new in Palette.PALETTES
        assert Palette(old).color_values == Palette(new).color_values
        assert Palette(f'{old}-inv').color_values == Palette(f'{new}-inv').color_values
