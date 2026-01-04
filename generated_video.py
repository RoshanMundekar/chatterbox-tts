from manim import *

class VideoScene(Scene):
    def construct(self):
        # Scene 1: What is AI
        self.add_sound("audio/scene_1.wav")
        
        title = Text("What is AI", font_size=54, color="#7c3aed").scale_to_fit_width(13).to_edge(UP, buff=0.5)
        definition_box = RoundedRectangle(width=13, height=2, color="#7c3aed").next_to(title, DOWN, buff=0.5)
        definition = Text("AI is a field of computer science that enables machines to think and act like humans.", font_size=24).scale_to_fit_width(12).move_to(definition_box)
        key_points = VGroup(
            Text("• AI uses algorithms to process information", font_size=18),
            Text("• AI can learn from data and improve over time", font_size=18),
            Text("• AI can perform tasks that typically require human intelligence", font_size=18)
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
        self.wait(8.9)  # Sync: audio=20.4s
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=0.5)

        # Scene 2: What AI Can Do
        self.add_sound("audio/scene_2.wav")
        
        title = Text("What AI Can Do", font_size=54, color="#7c3aed").scale_to_fit_width(13).to_edge(UP, buff=0.5)
        definition_box = RoundedRectangle(width=13, height=2, color="#7c3aed").next_to(title, DOWN, buff=0.5)
        definition = Text("AI can perform tasks that typically require human intelligence, such as reasoning, problem-solving, and learning from data.", font_size=24).scale_to_fit_width(12).move_to(definition_box)
        key_points = VGroup(
            Text("• Reasoning involves making decisions based on rules and logic", font_size=18),
            Text("• Problem-solving involves finding solutions to complex problems", font_size=18)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        key_points.next_to(definition_box, DOWN, buff=0.5)
        
        self.play(Write(title), run_time=1)
        self.wait(0.5)
        self.play(FadeIn(definition_box), Write(definition), run_time=1.5)
        self.wait(1.5)  
        self.play(Write(key_points[0]), run_time=1)
        self.wait(1)  
        self.play(Write(key_points[1]), run_time=1)
        self.wait(2)  
        self.wait(15.3)  # Sync: audio=24.8s
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=0.5)

        # Scene 3: Types of AI
        self.add_sound("audio/scene_3.wav")
        
        title = Text("Types of AI", font_size=54, color="#7c3aed").scale_to_fit_width(13).to_edge(UP, buff=0.5)
        definition_box = RoundedRectangle(width=13, height=2, color="#7c3aed").next_to(title, DOWN, buff=0.5)
        definition = Text("Narrow AI is designed to perform a specific task, while general AI is a hypothetical future AI that can perform any task that a human can.", font_size=24).scale_to_fit_width(12).move_to(definition_box)
        key_points = VGroup(
            Text("• Narrow AI is designed to perform a specific task", font_size=18),
            Text("• General AI is a hypothetical future AI that can perform any task that a human can", font_size=18)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        key_points.next_to(definition_box, DOWN, buff=0.5)
        
        self.play(Write(title), run_time=1)
        self.wait(0.5)
        self.play(FadeIn(definition_box), Write(definition), run_time=1.5)
        self.wait(1.5)  
        self.play(Write(key_points[0]), run_time=1)
        self.wait(1)  
        self.play(Write(key_points[1]), run_time=1)
        self.wait(2)  
        self.wait(12.3)  # Sync: audio=21.8s
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=0.5)

        # Scene 4: Real-world Applications
        self.add_sound("audio/scene_4.wav")
        
        title = Text("Real-world Applications", font_size=54, color="#7c3aed").scale_to_fit_width(13).to_edge(UP, buff=0.5)
        definition_box = RoundedRectangle(width=13, height=2, color="#7c3aed").next_to(title, DOWN, buff=0.5)
        definition = Text("AI is used in many real-world applications, including virtual assistants, image recognition, and predictive maintenance.", font_size=24).scale_to_fit_width(12).move_to(definition_box)
        key_points = VGroup(
            Text("• Virtual assistants use AI to understand and respond to user queries", font_size=18),
            Text("• Image recognition AI is used in self-driving cars to detect and recognize objects on the road", font_size=18),
            Text("• Predictive maintenance AI is used in industries to predict and prevent equipment failures", font_size=18)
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
        self.wait(19.3)  # Sync: audio=30.8s
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=0.5)

        # Scene 5: Real-world Applications (continued)
        self.add_sound("audio/scene_5.wav")
        
        title = Text("Real-world Applications (continued)", font_size=54, color="#7c3aed").to_edge(UP, buff=0.5)
        definition_box = RoundedRectangle(width=13, height=2, color="#7c3aed").next_to(title, DOWN, buff=0.5)
        definition = Text("AI is also used in healthcare to analyze medical images and diagnose diseases.", font_size=24).scale_to_fit_width(12).move_to(definition_box)
        key_points = VGroup(
            Text("• AI is used in healthcare to analyze medical images and diagnose diseases", font_size=18),
            Text("• AI-powered chatbots are used in customer service to provide 24/7 support", font_size=18)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        key_points.next_to(definition_box, DOWN, buff=0.5)
        
        self.play(Write(title), run_time=1)
        self.wait(0.5)
        self.play(FadeIn(definition_box), Write(definition), run_time=1.5)
        self.wait(1.5)  
        self.play(Write(key_points[0]), run_time=1)
        self.wait(1)  
        self.play(Write(key_points[1]), run_time=1)
        self.wait(2)  
        self.wait(9.4)  # Sync: audio=18.9s
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=0.5)

        # Scene 6: Key Takeaway
        self.add_sound("audio/scene_6.wav")
        
        title = Text("Key Takeaway", font_size=54, color="#7c3aed").scale_to_fit_width(13).to_edge(UP, buff=0.5)
        definition_box = RoundedRectangle(width=13, height=2, color="#7c3aed").next_to(title, DOWN, buff=0.5)
        definition = Text("AI is a field of computer science that enables machines to think and act like humans.", font_size=24).scale_to_fit_width(12).move_to(definition_box)
        key_points = VGroup(
            Text("• AI can perform tasks that typically require human intelligence", font_size=18),
            Text("• Narrow AI is designed to perform a specific task", font_size=18)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        key_points.next_to(definition_box, DOWN, buff=0.5)
        
        self.play(Write(title), run_time=1)
        self.wait(0.5)
        self.play(FadeIn(definition_box), Write(definition), run_time=1.5)
        self.wait(1.5)  
        self.play(Write(key_points[0]), run_time=1)
        self.wait(1)  
        self.play(Write(key_points[1]), run_time=1)
        self.wait(2)  
        self.wait(26.7)  # Sync: audio=36.2s
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=0.5)