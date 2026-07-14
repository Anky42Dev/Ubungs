def has_enough_resources(recipe, resources):
    """Вернуть True, если всех ингредиентов рецепта хватает."""
    for ingredient, amount in recipe.items():
        if ingredient == "цена":
            continue
        if resources.get(ingredient, 0) < amount:
            return False
    return True

def consume_resources(recipe, resources):
    """Вычесть количество ингредиентов рецепта из ресурсов."""
    for ingredient, amount in recipe.items():
        if ingredient == "цена":
            continue
        resources[ingredient] = resources[ingredient] - amount

def refill_resources(resources, starting):
    """Сбросить ресурсы к начальным значениям."""
    for key, value in starting.items():
        resources[key] = value