
def variablesDashboard(context,user):
    context['nombre_completo'] = user.get_full_name()
    context['nombre'] = user.get_first_name()
    context['foto'] = user.photo_url()
    context['plan'] = user.get_name_plan()
    context['plan_inicia'] = (user.plan != None and user.plan.isInicia())
    return context

