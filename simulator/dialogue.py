"""Constrain the local completion to alternate speakers, leaving the words open."""


def grammar(turns, first="Linus"):
    hosts = ["Linus", "Luke"] if first=="Linus" else ["Luke", "Linus"]
    rules = [f'"{hosts[i%2]}: " speech' for i in range(int(turns))]
    return 'root ::= '+r' "\n" '.join(rules)+'\n'+r'''speech ::= sentence (" " sentence)?
sentence ::= [^\n\r: \t".!?] [^\n\r:.!?]{0,350} [.!?]'''
