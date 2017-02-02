def variablesDashboard(context,perfil):
    context['nombre_completo'] = perfil.get_full_name()
    context['nombre'] = perfil.get_first_name()
    context['foto'] = perfil.photo_url()
    context['plan'] = perfil.get_name_plan()
    context['plan_inicia'] = (perfil.plan != None and perfil.plan.isInicia())
    return context

