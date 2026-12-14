# Drawing string art

## Choose the pin geometry for the intended image

Give each pin an ID and a board coordinate. A ring offers long crossing chords. Two rows or arcs can form a curved envelope by advancing their pin indices at different rates. Try a few straight spans and check the angles they make around the subject. A protected opening, such as a bridge arch and its reflection, needs enough legal chords around it to stay open. Change the anchor positions if every useful chord would cross it.

## Construct an ordered winding

For an envelope, pair pins by an index rule and include the actual connecting spans when a single continuous thread is specified. For tonal work, compare candidate chords starting at the current pin. Simulate the same thread width, opacity and light-on-dark or dark-on-light blending used for the final. Score the change in error along the entire chord, including protected background. Choose an improving destination, update the board and continue from that pin. A minimum pin separation or a penalty on immediate retracing can reduce buildup along the rim. Stop before additional spans would close a protected opening, or when no available chord improves the tonal match.

## Replay the thread

Save the pin coordinates and the ordered sequence of pin IDs. Render adjacent entries as straight spans, in order, with every endpoint on a pin. Represent any deliberate thread change explicitly. Check the result at viewing size for tonal masses and open backing, then inspect the crossing density where the apparent curve turns. If the background has filled in, review the earliest chords that crossed it or move the anchors. Verify the replay with the saved winding alone.
