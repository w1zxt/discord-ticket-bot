from app import ticket_name,build_bot
def test_name():
    assert ticket_name(123)=="ticket-123"
def test_commands():
    bot=build_bot(1)
    assert {c.name for c in bot.tree.get_commands()}=={"ticket","close_ticket"}
