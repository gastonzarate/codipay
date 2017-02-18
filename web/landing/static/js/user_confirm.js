$(document).ready(function(){
        $(".eliminar").click(function(){

             let confirma = confirm("¿Estás seguro que deseas eliminar tu Usuario? Tu usuario sera desactivado temporalmente y tu cuenta sera eliminda en 10 dias. Si te arrepientes puede iniciar sesion nuevamente. ");
             if(!confirma){
                return false;
            };
        });
    });