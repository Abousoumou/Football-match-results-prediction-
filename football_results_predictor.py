from itertools import product
from kivy.app import App
from kivy.uix.relativelayout import RelativeLayout
from kivy.lang import Builder
from math import ceil

class FootballResultsPredictor(RelativeLayout):
    def generate_combinations(self):
        try:
            num_matches = int(self.ids.matches_input.text)
            max_twos = int(self.ids.digit_two_input.text)
            min_ones = int(self.ids.digit_one_input.text)
            min_xs = int(self.ids.digit_x_input.text)
        except ValueError:
            self.ids.result_label.text = "Please enter valid numbers."
            return
        
        if num_matches <= 0 or max_twos < 0 or min_ones < 0 or min_xs < 0:
            self.ids.result_label.text = "Invalid input values."
            return
        
        outcomes = ['1', 'X', '2']
        combinations = list(product(outcomes, repeat=num_matches))
        formatted_combinations = [''.join(combination) for combination in combinations]
        
        # Filter combinations based on the criteria
        filtered_combinations = [
            combination for combination in formatted_combinations
            if combination.count('2') <= max_twos and
               combination.count('1') >= min_ones and
               combination.count('X') >= min_xs
        ]
        
        # Save the final filtered combinations to a text file
        with open("combinations.txt", "w") as file:
            file.write(f"Number of combinations: {len(filtered_combinations)}\n\n")
            for combination in filtered_combinations:
                file.write(combination + "\n")
        
        self.ids.total_combinations_label.text = f"==> Total combinations: {len(filtered_combinations)}"
        self.ids.cost_label.text = f"==> Cost: {ceil(len(filtered_combinations)/8)} TND"
        self.ids.result_label.text = "Combinations saved to combinations.txt"

class FootballResultsPredictorApp(App):
    def build(self):
        return FootballResultsPredictor()

if __name__ == "__main__":
    Builder.load_file("football_results_predictor.kv")
    FootballResultsPredictorApp().run()
        