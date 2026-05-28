#Завдання1

class Shoes:
    def __init__( self,gender,view_type,color,price,manufacturer,size ):
        self.gender=gender            
        self.view_type=view_type     
        self.color=color
        self.price=price
        self.manufacturer=manufacturer
        self.size=size

class ShoesView:
    def show_details( self,gender,view_type,color,price,manufacturer,size ):
        print( "\n -Інформація про взуття-" )
        print( "Стать людини- ",gender )
        print( "Вид взуття- ",view_type )
        print( "Колір- ",color)
        print( "Виробник- ",manufacturer )
        print( "Розмір:",size )
        print( "Ціна- ",price,"грн" )

class ShoesController:
    def __init__( self,model,view ):
        self.model=model
        self.view=view

    def change_price( self,new_price ):
        self.model.price=new_price

    def change_color( self,new_color ):
        self.model.color=new_color

    def update(self):
        self.view.show_details(
            self.model.gender, 
            self.model.view_type, 
            self.model.color, 
            self.model.price, 
            self.model.manufacturer, 
            self.model.size
        )

#Завдання2

class Recipe:
    def __init__( self,name,author,category,description,video_link,ingredients,cuisine ):
        self.name=name
        self.author=author
        self.category=category       
        self.description=description  
        self.video_link=video_link   
        self.ingredients=ingredients 
        self.cuisine=cuisine      

class RecipeView:
    def show_recipe( self,name,author,category,description,video_link,ingredients,cuisine ):
        print( "\n Рецепт" )
        print( "Назва продукту- ",name )
        print( "Автор продукту- ",author )
        print( "Тип продукту- ",category )
        print( "Кухня- ",cuisine )
        print( "Опис продукту- ",description )
        print( "Відео- ",video_link )
        print( "Інгредієнти- " )
        for item in ingredients:
            print( "  -",item )

class RecipeController:
    def __init__( self,model,view ):
        self.model=model
        self.view=view

    def change_author( self,new_author ):
        self.model.author=new_author

    def add_ingredient( self,new_item ):
        self.model.ingredients.append(new_item)

    def update(self):
        self.view.show_recipe(
            self.model.name, 
            self.model.author, 
            self.model.category, 
            self.model.description, 
            self.model.video_link, 
            self.model.ingredients, 
            self.model.cuisine
        )

shoes_model=Shoes( "чоловіче","кросовки","чорний",3400,"Nike",39 )
shoes_view=ShoesView()
shoes_controller=ShoesController( shoes_model,shoes_view )

shoes_controller.update()
shoes_controller.change_price( 2100 )
shoes_controller.update()

ingredients_data=[ "бур`як","мясо","капуста","картопля" ]
recipe_model=Recipe( "борщ","моя бабуся","перші страви","чудовий борщ","https://youtube.com",ingredients_data,"українська" )
recipe_view=RecipeView()
recipe_controller=RecipeController( recipe_model,recipe_view )

recipe_controller.update()
recipe_controller.add_ingredient( "Декілька ложек сметани" )
recipe_controller.update()