from manim import *

class VideoScene(Scene):
    def construct(self):
        # Scene 1: Who was Shivaji Maharaj
        self.add_sound("audio/scene_1.wav")
        
        title = Text("Who was Shivaji Maharaj?", font_size=54, color="#7c3aed").scale_to_fit_width(13).to_edge(UP, buff=0.5)
        definition_box = RoundedRectangle(width=13, height=2, color="#7c3aed").next_to(title, DOWN, buff=0.5)
        definition = Text("Shivaji Maharaj was a Maratha king who united India and resisted Mughal rule.", font_size=24).scale_to_fit_width(12).move_to(definition_box)
        key_points = VGroup(
            Text("• Born in 1630 in Shivneri Fort, Maharashtra.", font_size=18),
            Text("• Son of Shahaji Bhonsle and Jijabai, a devout Hindu woman.", font_size=18),
            Text("• Influenced by his mother's strong character and education in martial arts and politics.", font_size=18)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        key_points.next_to(definition_box, DOWN, buff=0.5)
        
        self.play(Write(title), run_time=1)
        self.wait(0.5)
        self.play(FadeIn(definition_box), Write(definition), run_time=1.5)
        self.wait(1.5)  
        self.play(Write(key_points[0]), run_time=1)
        self.wait(1)  
        self.play(Write(key_points[1]), run_time=1)
        self.wait(1)  
        self.play(Write(key_points[2]), run_time=1)
        self.wait(2)  
        self.wait(14.4)  # Sync: audio=25.9s
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=0.5)
        
        # Scene 2: Rise to Power
        self.add_sound("audio/scene_2.wav")
        
        title = Text("Rise to Power", font_size=54, color="#7c3aed").scale_to_fit_width(13).to_edge(UP, buff=0.5)
        definition_box = RoundedRectangle(width=13, height=2, color="#7c3aed").next_to(title, DOWN, buff=0.5)
        definition = Text("Shivaji's rise to power was marked by his initial successes and alliances.", font_size=24).scale_to_fit_width(12).move_to(definition_box)
        key_points = VGroup(
            Text("• Formed alliances with other Maratha leaders to expand his territory.", font_size=18),
            Text("• Conquered territories from Mughals and Bijapur through innovative military strategies.", font_size=18),
            Text("• Established the Maratha Empire, which became a major power in India.", font_size=18)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        key_points.next_to(definition_box, DOWN, buff=0.5)
        
        self.play(Write(title), run_time=1)
        self.wait(0.5)
        self.play(FadeIn(definition_box), Write(definition), run_time=1.5)
        self.wait(1.5)  
        self.play(Write(key_points[0]), run_time=1)
        self.wait(1)  
        self.play(Write(key_points[1]), run_time=1)
        self.wait(1)  
        self.play(Write(key_points[2]), run_time=1)
        self.wait(2)  
        self.wait(9.5)  # Sync: audio=21.0s
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=0.5)
        
        # Scene 3: Military Strategies and Tactics
        self.add_sound("audio/scene_3.wav")
        
        title = Text("Military Strategies and Tactics", font_size=54, color="#7c3aed").scale_to_fit_width(13).to_edge(UP, buff=0.5)
        definition_box = RoundedRectangle(width=13, height=2, color="#7c3aed").next_to(title, DOWN, buff=0.5)
        definition = Text("Shivaji's military strategies and tactics were innovative and effective.", font_size=24).scale_to_fit_width(12).move_to(definition_box)
        key_points = VGroup(
            Text("• Used guerrilla warfare and hit-and-run tactics to outmaneuver his enemies.", font_size=18),
            Text("• Made effective use of cavalry and infantry in his battles.", font_size=18),
            Text("• Developed innovative fortifications to protect his territories.", font_size=18)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        key_points.next_to(definition_box, DOWN, buff=0.5)
        
        self.play(Write(title), run_time=1)
        self.wait(0.5)
        self.play(FadeIn(definition_box), Write(definition), run_time=1.5)
        self.wait(1.5)  
        self.play(Write(key_points[0]), run_time=1)
        self.wait(1)  
        self.play(Write(key_points[1]), run_time=1)
        self.wait(1)  
        self.play(Write(key_points[2]), run_time=1)
        self.wait(2)  
        self.wait(9.3)  # Sync: audio=20.8s
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=0.5)
        
        # Scene 4: Legacy and Impact
        self.add_sound("audio/scene_4.wav")
        
        title = Text("Legacy and Impact", font_size=54, color="#7c3aed").scale_to_fit_width(13).to_edge(UP, buff=0.5)
        definition_box = RoundedRectangle(width=13, height=2, color="#7c3aed").next_to(title, DOWN, buff=0.5)
        definition = Text("Shivaji's legacy and impact on Indian history and culture are significant.", font_size=24).scale_to_fit_width(12).move_to(definition_box)
        key_points = VGroup(
            Text("• Unified India and resisted Mughal rule.", font_size=18),
            Text("• Promoted Hinduism and Marathi culture.", font_size=18),
            Text("• Inspired future Indian leaders, including Chhatrapati Sambhaji.", font_size=18)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        key_points.next_to(definition_box, DOWN, buff=0.5)
        
        self.play(Write(title), run_time=1)
        self.wait(0.5)
        self.play(FadeIn(definition_box), Write(definition), run_time=1.5)
        self.wait(1.5)  
        self.play(Write(key_points[0]), run_time=1)
        self.wait(1)  
        self.play(Write(key_points[1]), run_time=1)
        self.wait(1)  
        self.play(Write(key_points[2]), run_time=1)
        self.wait(2)  
        self.wait(8.4)  # Sync: audio=19.9s
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=0.5)
        
        # Scene 5: Real World Applications - Shivaji's Influence on Indian Nationalism
        self.add_sound("audio/scene_5.wav")
        
        title = Text("Real World Applications - Shivaji's Influence on Indian Nationalism", font_size=54, color="#7c3aed").scale_to_fit_width(13).to_edge(UP, buff=0.5)
        definition_box = RoundedRectangle(width=13, height=2, color="#7c3aed").next_to(title, DOWN, buff=0.5)
        definition = Text("Shivaji's legacy continues to inspire Indian nationalism today.", font_size=24).scale_to_fit_width(12).move_to(definition_box)
        key_points = VGroup(
            Text("• Shivaji's resistance to Mughal rule inspired the Indian national movement.", font_size=18),
            Text("• His promotion of Hinduism and Marathi culture continues to shape Indian identity.", font_size=18),
            Text("• Shivaji's legacy is still celebrated in India today.", font_size=18)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        key_points.next_to(definition_box, DOWN, buff=0.5)
        
        self.play(Write(title), run_time=1)
        self.wait(0.5)
        self.play(FadeIn(definition_box), Write(definition), run_time=1.5)
        self.wait(1.5)  
        self.play(Write(key_points[0]), run_time=1)
        self.wait(1)  
        self.play(Write(key_points[1]), run_time=1)
        self.wait(1)  
        self.play(Write(key_points[2]), run_time=1)
        self.wait(2)  
        self.wait(10.4)  # Sync: audio=21.9s
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=0.5)