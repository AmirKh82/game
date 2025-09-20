from django.db import models
from django.core.validators import MinValueValidator

class Game(models.Model):
    name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)
    current_turn = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"Game {self.id} - {self.name}"

class Player(models.Model):
    game = models.ForeignKey(Game, on_delete=models.CASCADE, related_name='players')
    name = models.CharField(max_length=100)
    money = models.PositiveIntegerField(default=1500) 
    position = models.PositiveIntegerField(default=0)   
    in_jail = models.BooleanField(default=False)
    jail_turns = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"{self.name} (Game {self.game.id})"

class Tile(models.Model):
    TILE_TYPES = [
        ('GO', 'Go'),
        ('PROPERTY', 'Property'),
        ('RAILROAD', 'Railroad'),
        ('UTILITY', 'Utility'),
        ('TAX', 'Tax'),
        ('CHANCE', 'Chance'),
        ('COMMUNITY', 'Community Chest'),
        ('JAIL', 'Jail'),
        ('GO_TO_JAIL', 'Go to Jail'),
        ('FREE_PARKING', 'Free Parking'),
    ]
    board_index = models.PositiveIntegerField(unique=True)  
    name = models.CharField(max_length=100)
    tile_type = models.CharField(max_length=20, choices=TILE_TYPES)
    price = models.PositiveIntegerField(null=True, blank=True)
    rent = models.PositiveIntegerField(null=True, blank=True)
    house_cost = models.PositiveIntegerField(null=True, blank=True)
    hotel_cost = models.PositiveIntegerField(null=True, blank=True)
    color_group = models.CharField(max_length=50, blank=True)

    def __str__(self):
        return f"{self.board_index} - {self.name}"

class PropertyOwnership(models.Model):
    player = models.ForeignKey(Player, on_delete=models.CASCADE, related_name='owned_properties')
    tile = models.OneToOneField(Tile, on_delete=models.CASCADE, limit_choices_to={'tile_type': 'PROPERTY'})
    houses = models.PositiveIntegerField(default=0, validators=[MinValueValidator(0)])
    hotel = models.BooleanField(default=False)
    mortgaged = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.tile.name} owned by {self.player.name}"

class Card(models.Model):
    CARD_TYPES = [
        ('CHANCE', 'Chance'),
        ('COMMUNITY', 'Community Chest'),
    ]
    card_type = models.CharField(max_length=20, choices=CARD_TYPES)
    description = models.TextField() 
    money_change = models.IntegerField(null=True, blank=True)
    move_to = models.PositiveIntegerField(null=True, blank=True)  
    get_out_of_jail = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.card_type} - {self.description[:30]}"

class Transaction(models.Model):
    game = models.ForeignKey(Game, on_delete=models.CASCADE, related_name='transactions')
    player = models.ForeignKey(Player, on_delete=models.CASCADE, related_name='transactions')
    amount = models.IntegerField()  
    description = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.player.name}: {self.amount} ({self.description})"

class DiceRoll(models.Model):
    game = models.ForeignKey(Game, on_delete=models.CASCADE, related_name='dice_rolls')
    player = models.ForeignKey(Player, on_delete=models.CASCADE)
    die1 = models.PositiveIntegerField()
    die2 = models.PositiveIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    def is_double(self):
        return self.die1 == self.die2

    def __str__(self):
        return f"{self.player.name} rolled {self.die1} and {self.die2}"
