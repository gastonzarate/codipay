$(document).ready(function(){

let boton = $('#btn-ejemplo');
	


$(".input-text").keyup(function(){

	let texto = $(".input-text").val();
	boton.html(texto);

});

$(".input-color").change(function(){

	let color = $(".input-color").val();
	boton.css("color",color);


});

$(".input-background-color").change(function(){

	let color = $(".input-background-color").val();
	boton.css("background-color",color);
	boton.css("border-color",color);

	});


$(".input-radio").click(function(){

	if($("#inlineCheckbox1").is(':checked')){

		
		boton.css("width","100px");
		boton.css("height","20px");
		boton.css("font-size","12px");
		boton.css("line-height","1.5px");
		boton.css("padding","1px 5px");
		boton.css("border-radius","3px");
		boton.css("top","0");
		let texto = $(".input-text").val();
		boton.html(texto);

	}

	if($("#inlineCheckbox2").is(':checked')){

		boton.css("width","140px");
		boton.css("height","34px");
		boton.css("font-size","14px");
		boton.css("line-height","1.42857143px");
		boton.css("padding","6px 12px");
		boton.css("border-radius","3px");
		boton.css("top","0");
		let texto = $(".input-text").val();
		boton.html(texto);

	}

	if($("#inlineCheckbox3").is(':checked')){

		boton.css("width","180px");
		boton.css("height","46px");
		boton.css("font-size","18px");
		boton.css("line-height","1.33px");
		boton.css("padding","10px 16px");
		boton.css("border-radius","6px");
		boton.css("top","0");
		let texto = $(".input-text").val();
		boton.html(texto);

	}



	

});

	$(".guardar").click(function(){

		let botonstyle = boton.attr("style");
		$(".estilo").val(botonstyle);

	});

});
