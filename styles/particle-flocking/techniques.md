# Drawing particle systems and flocks

## Give each particle state and a neighborhood

Start with a seeded set of positions and velocities. For flocking, let short-range separation prevent crowding, local alignment turn a particle toward the average heading, and cohesion draw it toward the neighborhood center. Handle an empty neighborhood without a steering contribution. Accumulate changes from the same snapshot of the flock before advancing any positions. A bounded turning acceleration preserves sweeping turns. For a large flock, bin positions into spatial cells and query adjacent cells within the interaction radius.

## Shape the event with space and time

Arrange emitters, boundaries or obstacles so there is a readable path through the picture. To split around a silhouette, steer in advance and test the predicted path against its edge. Late steering can leave particles inside the obstacle. Compare a few simulation times using the same seed. Pick the moment when the two streams separate or rejoin clearly. For sparks or drifting material, age, emission rate and lifetime can carry the change in density without any neighbor alignment.

## Draw the trace of an individual

Keep a short position history per particle when trails are needed. Break the history at respawn or a wrapped boundary so a stray diagonal cannot cross the image. Let the newest mark carry the heading and fade older marks according to their age. Check a single trajectory through a turn, then inspect the flock at display size. If the split collapses into an opaque patch, shorten the trails or reduce local density. Save the seed, time step, initial conditions and chosen frame so the same group can be drawn again.
