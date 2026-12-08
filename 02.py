robot_program = "byvryoororyvbvrryrroyoovrrvvorroybryrvorbobyooyyrorvyvvovoboroyoyoyovobovorvyrorbovryvvoryrvyoorvroooyyvyyyrvobbovoyorrroobryovoborvrvyrororbvoryrvyyrrrbborovryvovbyoyryoyyyrobbovrbbyrrvovrooorvoooorovboorbrvbroorvyrbbyoyyyrrbvyyyryvyrovrbrbryrobbvbroovovvyoyyryyvbryvybororooryooyorrrorvyovooyyyryvobrrvyrvvoovoyvobobyvvybryrooryorbvryborbvbooorrrbyobovrroyoovroborrvbyyybbrobbrrvroovvoovororrbbbyoyyobobyryrbryryorvbvorvrvoybrryoorrryrvoooyyoyvrobroyoyvbyyryoryvobyobbyobvvybrrbrvvvorvyrrbyvoorbyyoroorvbyovooorrryborryboorbybybyrbobrorroyrryooyooyborrbbobooroyboroybvrorororrvrrrbooooyobryyvvoroovyboyrrbyyoyvyooborovrrvboobovryovovbrvororoobobbryorrybboborryyoryryrvrryoyobryrybbrobryryrrovyyryvvoorboroyrroyboovovorryrybboybooyboobboyrrrrooyrorvyrrvyrvvoooovrvrrbrobbryoyrrrvvorryorrrrvorbyyoobrrvrboobvoyoyrbooryrbvbrobvoyyyovyoorvvvyovroobryorvbborvyoyrryyorrvoboyooyobvbryorryrvbyororryrvyyobvrroroorroovryryvbyvroyyyvoyoyryoryoyrbrvryyvboyyorvrrovorryovbryoobboyryrrbvrbybbbooobbvobbrvyyovry"

dist = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
}


def distance_a_b(a: str, b: str) -> int:
    pos_a = dist[a]
    pos_b = dist[b]
    if pos_b > pos_a:
        return pos_b - pos_a
    return 6 + pos_b - pos_a


def get_distance_total(program: str) -> int:
    distance_total = 0
    for index in range(len(program)):
        if index == 0:
            distance_total += distance_a_b("r", program[index])
        else:
            distance_total += distance_a_b(program[index - 1], program[index])
    return distance_total


print(f"Solution part1: {get_distance_total(robot_program)}")


def rearrange_program(program: str) -> str:
    d: dict[str, int] = {}
    for waypoint in program:
        d[waypoint] = d.get(waypoint, 0) + 1

    rearranged_program = ""
    for key in "rvbgyo":
        rearranged_program += key * d.get(key, 0)

    return rearranged_program


print(f"Rearranged vrvbvg is: {rearrange_program('vrvbvg')}")
print(f"Rearranged rybryb is: {rearrange_program('rybryb')}")

rearranged_program = rearrange_program(robot_program)
print(f"Solution part2: {get_distance_total(rearranged_program)}")
