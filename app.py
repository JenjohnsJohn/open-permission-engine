def permit(action, policies):
    granted = False
    if not isinstance(action, str) or not action.strip():
        return False
    for allow, deny in policies:
        if not isinstance(allow, (list,set)) or not isinstance(deny, (list,set)):
            return False
        if action in deny:
            return False
        granted |= action in allow
    return granted
