class Ingredient:
    """Base class for all ingredients."""
    category = "Generic"

    def __init__(self, name, quantity, unit):
        self.name = name
        self.quantity = quantity
        self.unit = unit

    def info(self):
        print(f"  [{self.category}] {self.name}: {self.quantity} {self.unit}")

    def prepare(self):
        print(f"  Preparing {self.name}...")

    def __str__(self):
        return f"{self.name} ({self.quantity} {self.unit})"


# ───── Level 1: Category children ─────
class Spice(Ingredient):
    category = "Spice"

    def __init__(self, name, quantity, unit, flavor):
        super().__init__(name, quantity, unit)
        self.flavor = flavor

    def info(self):
        super().info()
        print(f"      → flavor: {self.flavor}")

    def temper(self):
        print(f"  🌶️  Tempering {self.name} to release {self.flavor} aroma")


class Vegetable(Ingredient):
    category = "Vegetable"

    def __init__(self, name, quantity, unit, cut="cubes"):
        super().__init__(name, quantity, unit)
        self.cut = cut

    def info(self):
        super().info()
        print(f"      → cut: {self.cut}")

    def chop(self):
        print(f"  🔪 Chopping {self.name} into {self.cut}")


class Protein(Ingredient):
    category = "Protein"

    def __init__(self, name, quantity, unit, marination=None):
        super().__init__(name, quantity, unit)
        self.marination = marination

    def info(self):
        super().info()
        if self.marination:
            print(f"      → marination: {self.marination}")

    def marinate(self):
        if self.marination:
            print(f"  🧂 Marinating {self.name} with {self.marination}")
        else:
            print(f"  🧂 {self.name} ready (no marination)")


class Grain(Ingredient):
    category = "Grain"

    def __init__(self, name, quantity, unit, soak_time=30):
        super().__init__(name, quantity, unit)
        self.soak_time = soak_time

    def info(self):
        super().info()
        print(f"      → soak for {self.soak_time} min")

    def soak(self):
        print(f"  💧 Soaking {self.name} for {self.soak_time} minutes")


class Fat(Ingredient):
    category = "Fat"

    def __init__(self, name, quantity, unit, smoke_point="medium"):
        super().__init__(name, quantity, unit)
        self.smoke_point = smoke_point

    def info(self):
        super().info()
        print(f"      → smoke point: {self.smoke_point}")

    def heat(self):
        print(f"  🔥 Heating {self.name} (smoke point: {self.smoke_point})")


# ───── Level 2: Concrete ingredients (grandchildren) ─────
class Salt(Spice):
    def __init__(self, quantity=1, unit="tsp"):
        super().__init__("Salt", quantity, unit, "salty")

class Chilli(Spice):
    def __init__(self, quantity=1, unit="tsp"):
        super().__init__("Red Chilli Powder", quantity, unit, "hot & pungent")

class Turmeric(Spice):
    def __init__(self, quantity=0.5, unit="tsp"):
        super().__init__("Turmeric", quantity, unit, "earthy & bitter")

class Cumin(Spice):
    def __init__(self, quantity=1, unit="tsp"):
        super().__init__("Cumin Seeds", quantity, unit, "warm & nutty")

class GaramMasala(Spice):
    def __init__(self, quantity=1, unit="tsp"):
        super().__init__("Garam Masala", quantity, unit, "rich & warm blend")

class Onion(Vegetable):
    def __init__(self, quantity=2, unit="medium"):
        super().__init__("Onion", quantity, unit, cut="finely chopped")

class Tomato(Vegetable):
    def __init__(self, quantity=2, unit="medium"):
        super().__init__("Tomato", quantity, unit, cut="chopped")

class Peas(Vegetable):
    def __init__(self, quantity=0.5, unit="cup"):
        super().__init__("Green Peas", quantity, unit, cut="whole")

class Chicken(Protein):
    def __init__(self, quantity=1, unit="kg"):
        super().__init__("Chicken", quantity, unit, 
                        marination="yogurt + ginger-garlic + spices")

class Paneer(Protein):
    def __init__(self, quantity=250, unit="g"):
        super().__init__("Paneer", quantity, unit, marination="light")

class BasmatiRice(Grain):
    def __init__(self, quantity=750, unit="g"):
        super().__init__("Basmati Rice", quantity, unit, soak_time=30)

class Ghee(Fat):
    def __init__(self, quantity=4, unit="tbsp"):
        super().__init__("Ghee", quantity, unit, smoke_point="high")

class Oil(Fat):
    def __init__(self, quantity=4, unit="tbsp"):
        super().__init__("Cooking Oil", quantity, unit, smoke_point="medium")


# ───── Dish: composition + cooking steps ─────
class Dish:
    def __init__(self, name, servings=4):
        self.name = name
        self.servings = servings
        self.ingredients = []

    def add(self, *items):
        self.ingredients.extend(items)
        return self

    def show_ingredients(self):
        print(f"\n{'='*55}")
        print(f"🍽️  {self.name} — serves {self.servings}")
        print(f"{'='*55}")
        for i, ing in enumerate(self.ingredients, 1):
            print(f"{i}. ", end="")
            ing.info()

    def prep_all(self):
        print(f"\n{'─'*55}")
        print(f"📋 PREPARATION — {self.name}")
        print(f"{'─'*55}")
        for ing in self.ingredients:
            ing.prepare()

    def cook(self):
        raise NotImplementedError("Each dish must implement its own cooking!")


class Biryani(Dish):
    def __init__(self, servings=4):
        super().__init__("Chicken Biryani", servings)
        self.add(
            BasmatiRice(750, "g"),
            Chicken(1, "kg"),
            Onion(3, "medium"),
            Tomato(2, "medium"),
            Ghee(4, "tbsp"),
            Oil(3, "tbsp"),
            Salt(2, "tsp"),
            Chilli(1, "tsp"),
            Turmeric(0.5, "tsp"),
            Cumin(1, "tsp"),
            GaramMasala(1, "tsp"),
        )

    def cook(self):
        print(f"\n{'🔥'*20}")
        print(f"COOKING: {self.name}")
        print(f"{'🔥'*20}")
        print("1. Soak basmati rice for 30 min")
        print("2. Fry onions until golden brown (birista)")
        print("3. Marinate chicken with yogurt + spices for 1 hr")
        print("4. Cook rice till 70% done (drain water)")
        print("5. Layer rice + chicken + birista + mint + saffron milk")
        print("6. Dum on low heat for 25 min (sealed with dough)")
        print(f"✅ {self.name} ready for {self.servings}!")


class MattarPaneer(Dish):
    def __init__(self, servings=4):
        super().__init__("Mattar Paneer", servings)
        self.add(
            Paneer(250, "g"),
            Peas(0.5, "cup"),
            Onion(2, "medium"),
            Tomato(3, "medium"),
            Oil(3, "tbsp"),
            Salt(1, "tsp"),
            Chilli(1, "tsp"),
            Turmeric(0.5, "tsp"),
            Cumin(1, "tsp"),
            GaramMasala(1, "tsp"),
        )

    def cook(self):
        print(f"\n{'🔥'*20}")
        print(f"COOKING: {self.name}")
        print(f"{'🔥'*20}")
        print("1. Make onion-tomato gravy (fry onion, add tomato + spices)")
        print("2. Bhunna (cook till oil separates)")
        print("3. Add peas + water, cook till peas soft")
        print("4. Add paneer cubes, simmer 5 min")
        print("5. Garnish with cream + coriander")
        print(f"✅ {self.name} ready for {self.servings}!")


# ───── Demo ─────
if __name__ == "__main__":
    b = Biryani(servings=4)
    b.show_ingredients()
    b.prep_all()
    b.cook()

    print("\n\n")

    m = MattarPaneer(servings=4)
    m.show_ingredients()
    m.prep_all()
    m.cook()