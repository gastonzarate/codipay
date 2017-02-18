$(document).ready(function(){
        $(".edit-promotion").click(function(){
            alert('La promoción debe estar Finalizada para poder editarse');
            return false;
        });

        $(".eliminar").click(function(){

             let confirma = confirm("¿Estás seguro que deseas eliminar tu promoción? Esto eliminara los clientes de la misma.");
             if(!confirma){
                return false;
            };
        });
    });