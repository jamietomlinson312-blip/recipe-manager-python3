import csv

#sample recipe files
recipeFile1 = "./recipe_files/pasta.csv"
recipeFile2 = "./recipe_files/garlic_salmon.csv"
recipeFile3 = "./recipe_files/tomato_spinach_gnocchi.csv"

# hold recipes in a list
recipeCollection = []

# Recipe class
class Recipe:
    def __init__(self) -> None:
        self.title = ""
        self.ingredients = {} # ingredient is key, amount is value
        self.instructions = {} # step number is key, instruction is value

# function for loading new recipes from csv file
def loadRecipe(recipeFile):
    newRecipe = Recipe()
    with open(recipeFile) as fhand: # alias 
        reader = csv.reader(fhand)
        for row in reader: # reading through file
            if row[0] == "title":
                newRecipe.title = row[1]
            elif row[0] == "ingredients":
                newRecipe.ingredients[row[1]] = newRecipe.ingredients.get(row[1], row[2]) # adding to Recipe instance dictionaries
            elif row[0] == "instructions":
                newRecipe.instructions[row[1]] = newRecipe.instructions.get(row[1], row[2])
    recipeCollection.append(newRecipe) # appending new Recipe object to the recipe list

# calling loadRecipe to add recipes using .csv files
loadRecipe(recipeFile1)
loadRecipe(recipeFile2)
loadRecipe(recipeFile3)

# search function
def searchTitles():
    userSearch = input("Enter search value:")
    search = [recipe.title for recipe in recipeCollection if userSearch.lower() == recipe.title.lower()] # filtering by user input value using list comprehension
    for recipe in search:
        print(f'Title found: {recipe.title}') # outputting search results
    if search == []:
        print("recipe not found in collection")

# function for viewing all recipes
def viewRecipes():
    for recipe in recipeCollection: # looping through recipeCollection list and using f-strings to format the output
        print(f'\nTitle: {recipe.title}\n')
        print("Instructions:\n")
        for k,v in recipe.ingredients.items():
            print(f'{k}: {v}')

viewRecipes()
