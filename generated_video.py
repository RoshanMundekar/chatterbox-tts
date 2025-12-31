from manim import *

class VideoScene(Scene):
    def construct(self):
        # Scene 1: What are Linked Lists?
        self.add_sound("audio/scene_1.wav")
        title = Text("What are Linked Lists?", font_size=54, color=BLUE).scale_to_fit_width(13).to_edge(UP, buff=0.5)
        definition_box = RoundedRectangle(width=13, height=2, color=BLUE).next_to(title, DOWN, buff=0.5)
        definition = Text("Linked lists are a data structure where each element points to the next one.", font_size=24).scale_to_fit_width(12).move_to(definition_box)
        key_points = VGroup(
            Text("• Linked lists are dynamic", font_size=18),
            Text("• Efficient insertion and deletion", font_size=18),
            Text("• Numerous real-world applications", font_size=18)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        key_points.next_to(definition_box, DOWN, buff=0.5)
        
        self.play(Write(title), run_time=1)
        self.wait(0.5)
        self.play(FadeIn(definition_box), Write(definition), run_time=1.5)
        self.wait(1.5)  # Brief pause for definition
        self.play(Write(key_points[0]), run_time=1)
        self.wait(1)  # Brief pause for point 1
        self.play(Write(key_points[1]), run_time=1)
        self.wait(1)  # Brief pause for point 2
        self.play(Write(key_points[2]), run_time=1)
        self.wait(2)  # Final pause before transition
        self.wait(4.5)  # Sync: audio=16.0s
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=0.5)

        # Scene 2: Types of Linked Lists
        self.add_sound("audio/scene_2.wav")
        title = Text("Types of Linked Lists", font_size=54, color=BLUE).scale_to_fit_width(13).to_edge(UP, buff=0.5)
        definition_box = RoundedRectangle(width=13, height=2, color=BLUE).next_to(title, DOWN, buff=0.5)
        definition = Text("Linked lists can be categorized into several types based on their structure and functionality.", font_size=24).scale_to_fit_width(12).move_to(definition_box)
        key_points = VGroup(
            Text("• Singly linked lists", font_size=18),
            Text("• Doubly linked lists", font_size=18),
            Text("• Circularly linked lists", font_size=18)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        key_points.next_to(definition_box, DOWN, buff=0.5)
        
        self.play(Write(title), run_time=1)
        self.wait(0.5)
        self.play(FadeIn(definition_box), Write(definition), run_time=1.5)
        self.wait(1.5)  # Brief pause for definition
        self.play(Write(key_points[0]), run_time=1)
        self.wait(1)  # Brief pause for point 1
        self.play(Write(key_points[1]), run_time=1)
        self.wait(1)  # Brief pause for point 2
        self.play(Write(key_points[2]), run_time=1)
        self.wait(2)  # Final pause before transition
        self.wait(1.5)  # Sync: audio=13.0s
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=0.5)

        # Scene 3: Singly Linked List
        self.add_sound("audio/scene_3.wav")
        title = Text("Singly Linked List", font_size=54, color=BLUE).scale_to_fit_width(13).to_edge(UP, buff=0.5)
        definition_box = RoundedRectangle(width=13, height=2, color=BLUE).next_to(title, DOWN, buff=0.5)
        definition = Text("A singly linked list is a type of linked list where each node has a single pointer to the next node.", font_size=24).scale_to_fit_width(12).move_to(definition_box)
        key_points = VGroup(
            Text("• Efficient insertion and deletion at the end", font_size=18),
            Text("• Complex traversal and searching", font_size=18),
            Text("• Commonly used in web page navigation", font_size=18)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        key_points.next_to(definition_box, DOWN, buff=0.5)
        
        self.play(Write(title), run_time=1)
        self.wait(0.5)
        self.play(FadeIn(definition_box), Write(definition), run_time=1.5)
        self.wait(1.5)  # Brief pause for definition
        self.play(Write(key_points[0]), run_time=1)
        self.wait(1)  # Brief pause for point 1
        self.play(Write(key_points[1]), run_time=1)
        self.wait(1)  # Brief pause for point 2
        self.play(Write(key_points[2]), run_time=1)
        self.wait(2)  # Final pause before transition
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=0.5)

        # Scene 4: Doubly Linked List
        self.add_sound("audio/scene_4.wav")
        title = Text("Doubly Linked List", font_size=54, color=BLUE).scale_to_fit_width(13).to_edge(UP, buff=0.5)
        definition_box = RoundedRectangle(width=13, height=2, color=BLUE).next_to(title, DOWN, buff=0.5)
        definition = Text("A doubly linked list is a type of linked list where each node has pointers to both the next and previous nodes.", font_size=24).scale_to_fit_width(12).move_to(definition_box)
        key_points = VGroup(
            Text("• Efficient traversal and searching in both directions", font_size=18),
            Text("• Commonly used in database management systems", font_size=18),
            Text("• More complex to implement than singly linked lists", font_size=18)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        key_points.next_to(definition_box, DOWN, buff=0.5)
        
        self.play(Write(title), run_time=1)
        self.wait(0.5)
        self.play(FadeIn(definition_box), Write(definition), run_time=1.5)
        self.wait(1.5)  # Brief pause for definition
        self.play(Write(key_points[0]), run_time=1)
        self.wait(1)  # Brief pause for point 1
        self.play(Write(key_points[1]), run_time=1)
        self.wait(1)  # Brief pause for point 2
        self.play(Write(key_points[2]), run_time=1)
        self.wait(2)  # Final pause before transition
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=0.5)

        # Scene 5: Circularly Linked List
        self.add_sound("audio/scene_5.wav")
        title = Text("Circularly Linked List", font_size=54, color=BLUE).scale_to_fit_width(13).to_edge(UP, buff=0.5)
        definition_box = RoundedRectangle(width=13, height=2, color=BLUE).next_to(title, DOWN, buff=0.5)
        definition = Text("A circularly linked list is a type of linked list where the last node points back to the first node, forming a circle.", font_size=24).scale_to_fit_width(12).move_to(definition_box)
        key_points = VGroup(
            Text("• Efficient traversal and searching in a circular manner", font_size=18),
            Text("• Commonly used in applications where data needs to be accessed in a circular fashion", font_size=18),
            Text("• More complex to implement than singly linked lists", font_size=18)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        key_points.next_to(definition_box, DOWN, buff=0.5)
        
        self.play(Write(title), run_time=1)
        self.wait(0.5)
        self.play(FadeIn(definition_box), Write(definition), run_time=1.5)
        self.wait(1.5)  # Brief pause for definition
        self.play(Write(key_points[0]), run_time=1)
        self.wait(1)  # Brief pause for point 1
        self.play(Write(key_points[1]), run_time=1)
        self.wait(1)  # Brief pause for point 2
        self.play(Write(key_points[2]), run_time=1)
        self.wait(2)  # Final pause before transition
        self.wait(2.3)  # Sync: audio=13.8s
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=0.5)

        # Scene 6: Implementing Stack and Queue using Linked Lists
        self.add_sound("audio/scene_6.wav")
        title = Text("Implementing Stack and Queue using Linked Lists", font_size=54, color=BLUE).scale_to_fit_width(13).to_edge(UP, buff=0.5)
        definition_box = RoundedRectangle(width=13, height=2, color=BLUE).next_to(title, DOWN, buff=0.5)
        definition = Text("Linked lists can be used to implement stack and queue data structures.", font_size=24).scale_to_fit_width(12).move_to(definition_box)
        key_points = VGroup(
            Text("• Implementing stack using singly linked list", font_size=18),
            Text("• Implementing queue using doubly linked list", font_size=18),
            Text("• Efficient insertion and deletion operations", font_size=18)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        key_points.next_to(definition_box, DOWN, buff=0.5)
        
        self.play(Write(title), run_time=1)
        self.wait(0.5)
        self.play(FadeIn(definition_box), Write(definition), run_time=1.5)
        self.wait(1.5)  # Brief pause for definition
        self.play(Write(key_points[0]), run_time=1)
        self.wait(1)  # Brief pause for point 1
        self.play(Write(key_points[1]), run_time=1)
        self.wait(1)  # Brief pause for point 2
        self.play(Write(key_points[2]), run_time=1)
        self.wait(2)  # Final pause before transition
        self.wait(1.5)  # Sync: audio=13.0s
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=0.5)

        # Scene 7: Real-World Applications of Linked Lists
        self.add_sound("audio/scene_7.wav")
        title = Text("Real-World Applications of Linked Lists", font_size=54, color=BLUE).scale_to_fit_width(13).to_edge(UP, buff=0.5)
        definition_box = RoundedRectangle(width=13, height=2, color=BLUE).next_to(title, DOWN, buff=0.5)
        definition = Text("Linked lists have numerous real-world applications.", font_size=24).scale_to_fit_width(12).move_to(definition_box)
        key_points = VGroup(
            Text("• Database management systems", font_size=18),
            Text("• Web browsers", font_size=18),
            Text("• Music players", font_size=18)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        key_points.next_to(definition_box, DOWN, buff=0.5)
        
        self.play(Write(title), run_time=1)
        self.wait(0.5)
        self.play(FadeIn(definition_box), Write(definition), run_time=1.5)
        self.wait(1.5)  # Brief pause for definition
        self.play(Write(key_points[0]), run_time=1)
        self.wait(1)  # Brief pause for point 1
        self.play(Write(key_points[1]), run_time=1)
        self.wait(1)  # Brief pause for point 2
        self.play(Write(key_points[2]), run_time=1)
        self.wait(2)  # Final pause before transition
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=0.5)

        # Scene 8: Key Takeaway
        self.add_sound("audio/scene_8.wav")
        title = Text("Key Takeaway", font_size=54, color=BLUE).scale_to_fit_width(13).to_edge(UP, buff=0.5)
        definition_box = RoundedRectangle(width=13, height=2, color=BLUE).next_to(title, DOWN, buff=0.5)
        definition = Text("Linked lists are a fundamental data structure in computer science.", font_size=24).scale_to_fit_width(12).move_to(definition_box)
        key_points = VGroup(
            Text("• Efficient insertion and deletion operations", font_size=18),
            Text("• Numerous real-world applications", font_size=18),
            Text("• Essential for computer science students and professionals", font_size=18)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        key_points.next_to(definition_box, DOWN, buff=0.5)
        
        self.play(Write(title), run_time=1)
        self.wait(0.5)
        self.play(FadeIn(definition_box), Write(definition), run_time=1.5)
        self.wait(1.5)  # Brief pause for definition
        self.play(Write(key_points[0]), run_time=1)
        self.wait(1)  # Brief pause for point 1
        self.play(Write(key_points[1]), run_time=1)
        self.wait(1)  # Brief pause for point 2
        self.play(Write(key_points[2]), run_time=1)
        self.wait(2)  # Final pause before transition
        self.wait(5.2)  # Sync: audio=16.7s
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=0.5)