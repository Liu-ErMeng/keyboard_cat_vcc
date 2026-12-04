from pathlib import Path
import unittest

from PIL import Image

from sprite_art import (color_key_safe, responsive_offset,
                        tail_sway_angle, typing_hand_position)


ROOT = Path(__file__).resolve().parents[1]


class DeepSeekSpriteTests(unittest.TestCase):
    def test_renderer_keeps_animated_hands_and_does_not_delete_them(self):
        source = (ROOT / 'black_cat.py').read_text()
        render = source.split('def render_scene(', 1)[1].split('\ndef tick()', 1)[0]
        click_marks = render.index('if colors.click_marks')
        self.assertIn("for side in ('left','right'):", render[:click_marks])
        self.assertNotIn("c.delete('foreleg_left')", render)
        self.assertNotIn("c.delete('foreleg_right')", render)
        self.assertIn('typing_hand_position(', render)
        self.assertIn('image=deepseek_hand_photo(side,tilt)', render)
        self.assertIn('dx,dy=tx-rest[0],ty-rest[1]', render)

    def test_keydown_targets_a_hand_and_schedules_key_contact(self):
        source = (ROOT / 'black_cat.py').read_text()
        tick = source.split('def tick():', 1)[1].split('\ndef start_drag', 1)[0]
        self.assertIn('live.targets[side]=position', tick)
        self.assertIn('live.key_contact[k]=', tick)
        self.assertIn('live.stroke_origin[side]=live.paw_positions[side]', tick)

    def test_key_release_animates_the_hand_back_to_rest(self):
        source = (ROOT / 'black_cat.py').read_text()
        render = source.split('def render_scene(', 1)[1].split('\ndef tick()', 1)[0]
        tick = source.split('def tick():', 1)[1].split('\ndef start_drag', 1)[0]
        self.assertIn('pose.returning[side]', render)
        self.assertIn('live.returning[side]=True', tick)

    def test_scaled_sprite_and_tail_have_binary_alpha_for_color_key_window(self):
        sprite = Image.open(ROOT / 'assets' / 'deepseek_shark_girl.png').convert('RGBA')
        tail = Image.open(ROOT / 'assets' / 'deepseek_shark_tail.png').convert('RGBA')
        self.assertEqual(sprite.size, tail.size)
        self.assertGreater(tail.getchannel('A').getbbox()[2], 0)
        hands = [Image.open(ROOT / 'assets' / f'deepseek_hand_{side}.png').convert('RGBA')
                 for side in ('left', 'right')]
        for layer in hands:
            self.assertEqual(layer.size, sprite.size)
        self.assertEqual(sprite.size, tail.size)
        self.assertGreater(tail.getchannel('A').getbbox()[2], 0)
        for image in (sprite, tail, *hands):
            image = image.resize((250, 270), Image.Resampling.LANCZOS)
            alpha = color_key_safe(image).getchannel('A').histogram()
            self.assertEqual(sum(alpha[1:255]), 0)

    def test_sprite_reacts_to_mouse_and_recent_activity(self):
        left = responsive_offset(50, 145, 0)
        right = responsive_offset(350, 145, 0)
        typing = responsive_offset(199, 145, 1)
        self.assertLess(left[0], right[0])
        self.assertLess(typing[1], responsive_offset(199, 145, 0)[1])

    def test_renderer_uses_responsive_position_and_tail_layer(self):
        source = (ROOT / 'black_cat.py').read_text()
        render = source.split('def render_scene(', 1)[1].split('\ndef tick()', 1)[0]
        self.assertIn('responsive_offset(', render)
        self.assertIn('deepseek_tail_photo(', render)
        # The rebuilt tail tip lies on the lap, so it renders above the body.
        self.assertGreater(render.index('deepseek_tail_photo('),
                           render.index('image=deepseek_photo()'))

    def test_sprite_photo_uses_binary_alpha_processing(self):
        source = (ROOT / 'black_cat.py').read_text()
        self.assertIn('c.photo(deepseek_art, color_key=True)', source)
        self.assertIn('c.photo(rotated_tail, color_key=True)', source)
        self.assertIn('c.photo(rotated,color_key=True)', source)

    def test_renderer_has_face_and_torso_hitboxes_for_the_new_sprite(self):
        source = (ROOT / 'black_cat.py').read_text()
        render = source.split('def render_scene(', 1)[1].split('\ndef tick()', 1)[0]
        self.assertIn("tags='deepseek_face'", render)
        self.assertIn("tags='deepseek_torso'", render)

    def test_typing_hand_travels_from_rest_through_lift_to_key(self):
        rest = (160, 150)
        lift = (175, 205)
        key = (220, 330)
        self.assertEqual(typing_hand_position(rest, lift, key, 0), rest)
        self.assertEqual(typing_hand_position(rest, lift, key, 0.46), lift)
        self.assertEqual(typing_hand_position(rest, lift, key, 1), key)

    def test_hand_return_path_reaches_the_rest_position(self):
        key = (220, 330)
        lift = (190, 275)
        rest = (177, 214)
        self.assertEqual(typing_hand_position(key, lift, rest, 0), key)
        self.assertEqual(typing_hand_position(key, lift, rest, 1), rest)

    def test_tail_wags_only_while_the_pet_is_active(self):
        import math
        self.assertEqual(tail_sway_angle(1, 0), 0)
        self.assertAlmostEqual(tail_sway_angle(math.pi / 2, 1), 8)
        self.assertAlmostEqual(tail_sway_angle(3 * math.pi / 2, 1), -8)


if __name__ == '__main__':
    unittest.main()
