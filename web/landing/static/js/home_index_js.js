$(document).ready(function() {
     


            var flag = false;

            $('#side-nav').click(function(){
                
                if(!flag){
                    $(body).addClass("mini-navbar");
                    flag = true;
                }
                else{

                    $("#body").removeClass("mini-navbar");
                    flag = false;
                }

            });
});