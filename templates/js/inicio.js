$(document).ready(function(){
    $ ('.open-popup-link').magnificPopup({ type : 'inline' , midClick : true});
    $ ('.open-popup-contacto').magnificPopup({ type : 'inline' , midClick : true});
    
    let estaMaximo = false;

    moverSinPreguntar(768);
    

    $(window).resize(function(){
		mover(768);
	});

	

	function mover(num){
		if ($(window).width() < num){
			if(estaMaximo===true){
				$("#mark").insertAfter("#mork");
				$("#mork").insertAfter("#panel-raro");
				estaMaximo = false;
			}
		}else{
			if(estaMaximo===false){
				$("#mork").insertAfter("#mark");
				$("#mark").insertBefore("#panel-raro");
				estaMaximo=true;
			}
		}
	};

	function moverSinPreguntar(num){
		if ($(window).width() < num){
			$("#mark").insertAfter("#mork");
			$("#mork").insertAfter("#panel-raro");
			estaMaximo = false;
		}else{
			$("#mork").insertAfter("#mark");
			$("#mark").insertBefore("#panel-raro");
			estaMaximo=true;
		}
	};
});
