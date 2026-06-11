from django.shortcuts import render
from .models import GraphConf
from .forms import optionsForm,configForm,userForm
from .utils import *
from django.contrib.auth.decorators import login_required

def testview(request):
    return render(request,"graphtest.html")

#Main view of Graph App
@login_required #Require login to access the view
def graphAppView(request):
    #Initialize
    opt_form=optionsForm()
    config_form=configForm()
    graph=None
    graph_aux=None
    #Visible results on view
    results_dict={
        'formula':"",
        'max':[],
        'min':[],
        'roots':[],
        'xlim':"",
        'limit':"",
        'diff':"",
        'int':"",
        'x_nroot':"",
        'nroot':"",
        'x_nint_inf':"",
        'x_nint_sup':"",
        'nint':"",
        'fft':[],
        'fftfreq':[],
        'fft_max_freq':[], #Information about frequency peakes in FFT
        'lagr':[],
        'lagr_points':"" #Information about points used in Lagrange interpolation and max error
    }

    
    #Submit in apply ccnfig
    if request.method == "POST":
        if "btn_options" in request.POST:

            opt_form=optionsForm(request.POST)
            if opt_form.is_valid():

                data=opt_form.cleaned_data

                #Input values from form
                formula_input=data['formula']
                results_dict['formula']=formula_input
                xinf=data['xinf']
                xsup=data['xsup']
                yinf=data['yinf']
                ysup=data['ysup']
                xlim=data['xlim']
                results_dict['xlim']=xlim
                x_numeric_root=data['x_numeric_root']
                xinf_integrate=data['xinf_integrate']
                xsup_integrate=data['xsup_integrate']

                #Checked options for function analysis
                checked_options=[data['calc_max_min'],data['calc_roots'],data['calc_diff'],
                                data['calc_int'],data['calc_fft'],data['calc_interp']]

                #Functions from utils.py for checked options
                checked_functions=[get_max_min,get_roots,get_derivative,get_integral,get_fft,get_interpolation_lagrange]

                #Apply functions for checked options
                for i in range(len(checked_options)):
                    if checked_options[i]: #if the option is checked
                        results_dict=checked_functions[i](formula_input,xinf,xsup,results_dict)

                #Functions for input options
                if xlim: #Limit
                    results_dict=get_limit(formula_input,xinf,xsup,results_dict,xlim)
                if x_numeric_root: #Numeric root
                    results_dict=get_numeric_root(formula_input,xinf,xsup,results_dict,x_numeric_root)
                if xinf_integrate and xsup_integrate: #Numeric integration
                    results_dict=get_numeric_integration(formula_input,xinf,xsup,results_dict,xinf_integrate,xsup_integrate)

                #Graph
                graph=graph_function(formula_input,xinf,xsup,yinf,ysup,results_dict,graph)
                graph_aux=graph_function_aux(formula_input,xinf,xsup,yinf,ysup,results_dict,graph_aux)

        elif "btn_config" in request.POST:

            #Clone post data to modify the user field for validate the form
            post_data = request.POST.copy()
            post_data['user'] = request.user.id #Force the user field to be the current user

            config_form=configForm(post_data)
            opt_form=optionsForm(request.POST)

            if config_form.is_valid() and opt_form.is_valid():
                config_data=config_form.cleaned_data
                data=opt_form.cleaned_data

                #Input values from form
                formula_input=data['formula']
                results_dict['formula']=formula_input
                xinf=data['xinf']
                xsup=data['xsup']
                yinf=data['yinf']
                ysup=data['ysup']
                xlim=data['xlim']
                results_dict['xlim']=xlim
                x_numeric_root=data['x_numeric_root']
                xinf_integrate=data['xinf_integrate']
                xsup_integrate=data['xsup_integrate']

                #Checked options for function analysis
                checked_options=[data['calc_max_min'],data['calc_roots'],data['calc_diff'],
                                data['calc_int'],data['calc_fft'],data['calc_interp']]

                #Functions from utils.py for checked options
                checked_functions=[get_max_min,get_roots,get_derivative,get_integral,get_fft,get_interpolation_lagrange]

                #Apply functions for checked options
                for i in range(len(checked_options)):
                    if checked_options[i]: #if the option is checked
                        results_dict=checked_functions[i](formula_input,xinf,xsup,results_dict)

                #Functions for input options
                if xlim: #Limit
                    results_dict=get_limit(formula_input,xinf,xsup,results_dict,xlim)
                if x_numeric_root: #Numeric root
                    results_dict=get_numeric_root(formula_input,xinf,xsup,results_dict,x_numeric_root)
                if xinf_integrate and xsup_integrate: #Numeric integration
                    results_dict=get_numeric_integration(formula_input,xinf,xsup,results_dict,xinf_integrate,xsup_integrate)

                #Graph
                graph=graph_function(formula_input,xinf,xsup,yinf,ysup,results_dict,graph)
                graph_aux=graph_function_aux(formula_input,xinf,xsup,yinf,ysup,results_dict,graph_aux)

                #Additional save config data in BBDD
                config_obj=GraphConf()
                config_obj.user=request.user
                config_obj.name=config_data['name']
                config_obj.description=config_data['description']
                config_obj.formula=formula_input
                config_obj.xinf=xinf
                config_obj.xsup=xsup
                config_obj.yinf=yinf
                config_obj.ysup=ysup
                config_obj.max_fx=results_dict['max']
                config_obj.min_fx=results_dict['min']
                config_obj.roots=results_dict['roots']
                config_obj.xlim=xlim
                config_obj.limit=results_dict['limit']
                config_obj.int_f=results_dict['int']
                config_obj.diff_f=results_dict['diff']
                config_obj.module_fft=results_dict['fft']
                config_obj.x_numeric_root=x_numeric_root
                config_obj.numeric_root=float(results_dict['nroot']) if results_dict['nroot']!="" else 0.0
                config_obj.xinf_integrate=xinf_integrate
                config_obj.xsup_integrate=xsup_integrate
                config_obj.num_integrate=results_dict['nint']
                config_obj.interpolation_lagr=results_dict['lagr']
                # Convert base64 graph to ImageField and save in model
                if graph:
                    image_file = base64_to_image_file(graph, filename_prefix=f"main_{config_obj.name}")
                    if image_file:
                        config_obj.graph_image.save(image_file.name, image_file, save=False)
                
                if graph_aux:
                    image_file_aux = base64_to_image_file(graph_aux, filename_prefix=f"aux_{config_obj.name}")
                    if image_file_aux:
                        config_obj.graph_image_aux.save(image_file_aux.name, image_file_aux, save=False)
                config_obj.save() #Save config in BBDD
        
        elif "btn_load" in request.POST:
            #Name input for load config
            name_load=request.POST.get("name")

            #Get all inputs of the config with the name input
            try:
                config_obj=GraphConf.objects.get(name=name_load,user=request.user)

                # Fill out the forms with the config data
                config_form = configForm(instance=config_obj)
                opt_form = optionsForm(initial={
                    'formula': config_obj.formula,
                    'xinf': config_obj.xinf,
                    'xsup': config_obj.xsup,
                    'yinf': config_obj.yinf,
                    'ysup': config_obj.ysup,
                    'xlim': config_obj.xlim,
                    'x_numeric_root': config_obj.x_numeric_root,
                    'xinf_integrate': config_obj.xinf_integrate,
                    'xsup_integrate': config_obj.xsup_integrate,
                })

                #Input values from config
                formula_input=config_obj.formula
                results_dict['formula']=formula_input
                xinf=config_obj.xinf
                xsup=config_obj.xsup
                yinf=config_obj.yinf
                ysup=config_obj.ysup
                xlim=config_obj.xlim
                results_dict['xlim']=xlim
                x_numeric_root=config_obj.x_numeric_root
                xinf_integrate=config_obj.xinf_integrate
                xsup_integrate=config_obj.xsup_integrate

                #Results from config
                results_dict['max']=config_obj.max_fx
                results_dict['min']=config_obj.min_fx
                results_dict['roots']=config_obj.roots
                results_dict['limit']=config_obj.limit
                results_dict['diff']=config_obj.diff_f
                results_dict['int']=config_obj.int_f
                results_dict['fft']=config_obj.module_fft
                results_dict['x_nroot']=config_obj.x_numeric_root
                results_dict['nroot']=config_obj.numeric_root
                results_dict['x_nint_inf']=config_obj.xinf_integrate
                results_dict['x_nint_sup']=config_obj.xsup_integrate
                results_dict['nint']=config_obj.num_integrate
                results_dict['lagr']=config_obj.interpolation_lagr

                #Graph from config (if exists)
                graph = graph_function(formula_input, config_obj.xinf, config_obj.xsup, config_obj.yinf, config_obj.ysup, results_dict, graph)
                graph_aux = graph_function_aux(formula_input, config_obj.xinf, config_obj.xsup, config_obj.yinf, config_obj.ysup, results_dict, graph_aux)

            except GraphConf.DoesNotExist:
                graph=None
                graph_aux=None



    #print(graph,graph_aux)
    context={'configForm':config_form,'optionsForm':opt_form,
             'graph':graph,'graph_aux':graph_aux,
             'results':results_dict}
    return render(request,'graphApp.html',context)


