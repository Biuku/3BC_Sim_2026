# ABSim v0.04 — Call & Data Map

Solid arrows = function/method calls. Dotted arrows = reads data.

```mermaid
graph TD
    subgraph Data["Data Structures"]
        PITCH_TYPES
        ZONE_LOCATIONS
        EDGE_LOCATIONS
        PITCH_WEIGHTS
        ZONE_WEIGHTS
    end

    subgraph AtBatClass["AtBat (class)"]
        AB_init["__init__"]
        AB_count["count()"]
        AB_add_ball["add_ball()"]
        AB_add_strike["add_strike()"]
        AB_is_BB["is_BB()"]
        AB_is_K["is_K()"]
    end

    welcome["welcome()"]
    get_situation["get_situation()"]
    weighted_pick["weighted_pick()"]
    choose_actual_pitch["choose_actual_pitch()"]
    build_options["build_options()"]
    display_options["display_options()"]
    simulate_pitch_outcome["simulate_pitch_outcome()"]
    main["main()"]

    main --> welcome
    main --> AB_init
    main --> choose_actual_pitch
    main --> build_options
    main --> display_options
    main --> AB_count
    main --> simulate_pitch_outcome
    main --> AB_add_ball
    main --> AB_add_strike
    main --> AB_is_BB
    main --> AB_is_K

    choose_actual_pitch --> get_situation
    choose_actual_pitch --> weighted_pick
    choose_actual_pitch -. reads .-> PITCH_WEIGHTS
    choose_actual_pitch -. reads .-> ZONE_WEIGHTS
    choose_actual_pitch -. reads .-> ZONE_LOCATIONS
    choose_actual_pitch -. reads .-> EDGE_LOCATIONS

    build_options -. reads .-> PITCH_TYPES
    build_options -. reads .-> ZONE_LOCATIONS
    build_options -. reads .-> EDGE_LOCATIONS
```
