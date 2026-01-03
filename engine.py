from entity import Entity
from game_map import GameMap
from input_handlers import EventHandler


class Engine:
    def __init__(
        self,
        entities: set[Entity],
        event_handler: EventHandler,
        player: Entity,
        game_map: GameMap,
    ):
        self.entities: set[Entity] = entities
        self.event_handler: EventHandler = event_handler
        self.player: Entity = player
        self.game_map: GameMap = game_map

    def handle_events(self, events) -> None:
        for event in events:
            action = self.event_handler.dispatch(event)

            if action is None:
                continue

            action.perform(self, self.player)

    def render(self, console, context) -> None:
        self.game_map.render(console)

        for entity in self.entities:
            console.print(entity.x, entity.y, entity.char, fg=entity.color)

        context.present(console)
        console.clear()
