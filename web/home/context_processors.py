def dashboard(request):
    user = request.user

    if user.is_autenticathed:

        return {
            'nombre_completo': user.get_full_name(),
            'nombre' : user.get_first_name(),
            'foto': user.photo_url(),
            'plan': user.get_name_plan(),
            'plan_inicia': (user.plan != None and user.plan.isInicia())
        }
    else :
        return {}