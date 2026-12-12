"""Pure synthetic authorization fixture. No network, shell or effects."""
def permit(status):
    return (type(status) is dict and status.get('locked') is False
            and status.get('stateKnown') is True and status.get('lockHeld') is True)
