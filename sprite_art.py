import math


def color_key_safe(image, threshold=128):
    image = image.convert('RGBA')
    alpha = image.getchannel('A')
    image.putalpha(alpha.point(lambda value: 255 if value >= threshold else 0))
    return image


def responsive_offset(mouse_x, mouse_y, activity):
    activity = max(0.0, min(1.0, activity))
    offset_x = max(-8.0, min(8.0, (mouse_x - 199.0) * 0.065))
    offset_y = max(-4.0, min(4.0, (mouse_y - 145.0) * 0.035)) - 4.0 * activity
    return round(offset_x, 2), round(offset_y, 2)


def typing_hand_position(rest, lift, target, progress):
    progress = max(0.0, min(1.0, progress))
    if progress <= .46:
        start, end = rest, lift
        phase = progress / .46
    else:
        start, end = lift, target
        phase = (progress - .46) / .54
    eased = phase * phase * (3 - 2 * phase)
    return tuple(round(a + (b - a) * eased, 3) for a, b in zip(start, end))


def tail_sway_angle(phase, activity):
    activity = max(0.0, min(1.0, activity))
    return 8.0 * activity * math.sin(phase)
