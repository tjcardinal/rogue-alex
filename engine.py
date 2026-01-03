from tcod.map import compute_fov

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
        self.update_fov()

    def handle_events(self, events) -> None:
        for event in events:
            action = self.event_handler.dispatch(event)

            if action is None:
                continue

            action.perform(self, self.player)
            self.update_fov()

    def update_fov(self) -> None:
        """Recompute visbile area base on player pov."""
        self.game_map.visible[:] = compute_fov(
            self.game_map.tiles["transparent"],
            (self.player.x, self.player.y),
            radius=8,
        )

        self.game_map.explored |= self.game_map.visible

    def render(self, console, context) -> None:
        self.game_map.render(console)

        for entity in self.entities:
            if self.game_map.visible[entity.x, entity.y]:
                console.print(entity.x, entity.y, entity.char, fg=entity.color)

        context.present(console)
        console.clear()
