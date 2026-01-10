from manim import *

class VideoScene(Scene):
    def construct(self):
        # Scene 1: What is AI
        self.add_sound("audio/scene_1.wav")
        
        title = Text("What is AI", font_size=54, color="#7c3aed").scale_to_fit_width(13).to_edge(UP, buff=0.5)
        definition_box = RoundedRectangle(width=13, height=2, color="#7c3aed").next_to(title, DOWN, buff=0.5)
        definition = Text("AI = Artificial Intelligence that learns from data patterns.", font_size=24).scale_to_fit_width(12).move_to(definition_box)
        key_points = VGroup(
            Text("• Uses algorithms to make decisions", font_size=18),
            Text("• Can perform tasks that typically require human intelligence", font_size=18),
            Text("• Examples include virtual assistants and image recognition", font_size=18)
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
        self.wait(12.1)  # Sync: audio=23.6s
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=0.5)
        
        # Scene 2: Real-World Analogy
        self.add_sound("audio/scene_2.wav")
        
        title = Text("Real-World Analogy", font_size=54, color="#7c3aed").scale_to_fit_width(13).to_edge(UP, buff=0.5)
        definition_box = RoundedRectangle(width=13, height=2, color="#7c3aed").next_to(title, DOWN, buff=0.5)
        definition = Text("AI is like a smart home device that learns from data patterns.", font_size=24).scale_to_fit_width(12).move_to(definition_box)
        key_points = VGroup(
            Text("• Can learn from data and make decisions", font_size=18),
            Text("• Can adapt to new situations and preferences", font_size=18),
            Text("• Examples include virtual assistants and image recognition", font_size=18)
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
        self.wait(9.7)  # Sync: audio=21.2s
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=0.5)
        
        # Scene 3: What AI Can Do
        self.add_sound("audio/scene_3.wav")
        
        title = Text("What AI Can Do", font_size=54, color="#7c3aed").scale_to_fit_width(13).to_edge(UP, buff=0.5)
        definition_box = RoundedRectangle(width=13, height=2, color="#7c3aed").next_to(title, DOWN, buff=0.5)
        definition = Text("AI can perform tasks like Machine Learning, Natural Language Processing, and Computer Vision.", font_size=24).scale_to_fit_width(12).move_to(definition_box)
        key_points = VGroup(
            Text("• Machine Learning: learns from data to make predictions", font_size=18),
            Text("• Natural Language Processing: understands human language", font_size=18),
            Text("• Computer Vision: recognizes images", font_size=18)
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
        self.wait(10.0)  # Sync: audio=21.5s
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=0.5)
        
        # Scene 4: How AI Works
        self.add_sound("audio/scene_4.wav")
        
        title = Text("How AI Works", font_size=54, color="#7c3aed").scale_to_fit_width(13).to_edge(UP, buff=0.5)
        definition_box = RoundedRectangle(width=13, height=2, color="#7c3aed").next_to(title, DOWN, buff=0.5)
        definition = Text("AI uses algorithms to make decisions based on data.", font_size=24).scale_to_fit_width(12).move_to(definition_box)
        key_points = VGroup(
            Text("• Algorithms: decision trees, neural networks", font_size=18),
            Text("• Data: training, testing, validation", font_size=18),
            Text("• AI systems learn from data to make predictions", font_size=18)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        key_points.next_to(definition_box, DOWN, buff=0.5)
        
        equations = VGroup(
            MathTex(r"y = mx + b", font_size=30).scale_to_fit_width(12).to_edge(DOWN, buff=0.8),
            MathTex(r"f(x) = sin(x)", font_size=36)
        )
        
        self.play(Write(title), run_time=1)
        self.wait(0.5)
        self.play(FadeIn(definition_box), Write(definition), run_time=1.5)
        self.wait(1.5)  
        self.play(Write(key_points[0]), run_time=1)
        self.wait(1)  
        self.play(Write(key_points[1]), run_time=1)
        self.wait(1)  
        self.play(Write(key_points[2]), run_time=1)
        self.wait(1)  
        self.play(Write(equations[0]), run_time=1)
        self.wait(1)  
        self.play(Write(equations[1]), run_time=1)
        self.wait(2)  
        self.wait(6.6)  # Sync: audio=22.1s
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=0.5)
        
        # Scene 5: Real-World Examples
        self.add_sound("audio/scene_5.wav")
        
        title = Text("Real-World Examples", font_size=54, color="#7c3aed").scale_to_fit_width(13).to_edge(UP, buff=0.5)
        definition_box = RoundedRectangle(width=13, height=2, color="#7c3aed").next_to(title, DOWN, buff=0.5)
        definition = Text("AI is used in many industries and daily life.", font_size=24).scale_to_fit_width(12).move_to(definition_box)
        key_points = VGroup(
            Text("• Virtual assistants: Siri, Alexa, Google Assistant", font_size=18),
            Text("• Image recognition: self-driving cars, facial recognition", font_size=18),
            Text("• Predictive maintenance: reduces downtime and increases efficiency", font_size=18)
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
        self.wait(8.2)  # Sync: audio=19.7s
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=0.5)
        
        # Scene 6: Key Takeaway
        self.add_sound("audio/scene_6.wav")
        
        title = Text("Key Takeaway", font_size=54, color="#7c3aed").scale_to_fit_width(13).to_edge(UP, buff=0.5)
        definition_box = RoundedRectangle(width=13, height=2, color="#7c3aed").next_to(title, DOWN, buff=0.5)
        definition = Text("AI is a powerful technology that learns from data and makes decisions.", font_size=24).scale_to_fit_width(12).move_to(definition_box)
        key_points = VGroup(
            Text("• Can learn from data and make decisions", font_size=18),
            Text("• Used in many industries and daily life", font_size=18),
            Text("• Has the potential to improve our lives and make tasks easier", font_size=18)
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
        self.wait(11.9)  # Sync: audio=23.4s
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=0.5)