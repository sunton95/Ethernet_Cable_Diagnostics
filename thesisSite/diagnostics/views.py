from django.http import HttpResponse

from django.template import loader
from django.shortcuts import render
from .functions.hex_convert import *
from .functions.cable_diagnostics import *
from .functions.forms import *

def index(request):
    """
    Renders the index page
    """
    if request.method == "POST":
        form = DiagnosticsForm(request.POST)

        if form.is_valid():
            if int(form.cleaned_data['single_test']):
                VCT()
                result = fake_result()
            else:
                result = diagnostic_test()
                skew_polarity_result = skew_test()
                VCT_result = VCT()
                save_data(result, skew_polarity_result, VCT_result)

            context = dict({
                "form":form,
                "result":result,
                "VCT_result":VCT_result,
                "skew_polarity_result":skew_polarity_result
            })

    else:
        form = DiagnosticsForm()
        result = fake_result()

        context = dict({
            "form":form,
            "result":result
        })

    return render(request, "index.html", context)

def packetgen(request):
    """
    View containing the settings and result for running a Packet generator on PHY
    """
    #test_length = 0.04 # Packet gen test length in hours, (0.0166 is 1 min)

    form = PacketForm(request.POST)

    if request.method == "POST":
        if form.is_valid():
            test_length = float(form.cleaned_data['test'])
            packet_generator(test_length)

    context = dict({
            "form":form,
        })
    
    return render(request, "packetGen.html", context)

def settings(request):
    """
    Settings view,
    All settings for the cable diagnostics can be modified in this view
    """
    if request.method == "POST":
        if 'settings_form' in request.POST:
            form_settings = SettingsForm(request.POST)
            if form_settings.is_valid():
                save_settings(form_settings)
                print("save settings")
        else:
            form_settings = SettingsForm()
            initial_settings(form_settings)
            disable_link_pulse()
            print("Pulse disable")
    else:
        form_settings = SettingsForm()
        initial_settings(form_settings)

    context = dict({
        "form_settings":form_settings,
        "graph": threshold_graph(form_settings)
    })

    return render(request, "settings.html", context)