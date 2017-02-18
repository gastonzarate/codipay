$(document).ready(function(){
	let principal_oculto = false;
	$("#secundario").hide();

	ocultarArchivo();

	$("#id_tipo_campania").change(function(){
		ocultarArchivo()
	});

	$("#configuraciones-avanzadas").click(function(){
		if(principal_oculto){
			principal_oculto=false;
			$("#principal").show();
			$("#secundario").hide();

		}else{
			principal_oculto=true;
			$("#principal").hide();
			$("#secundario").show();
		}
	});

	$(".enviar").click(function(){
		if($('div.checkbox-group.required :checkbox:checked').length === 0){
			alert("Debe seleccionar al menos una red social");
			return false;
		}else if($("#id_tipo_campania option:selected").html()==='Archivo' && $("#id_archivo_url").val()<1 && !$('#id_archivo').val()){
			alert("Debe ingresar una URL o subir el archivo a compartir");
			return false;
		}
	});

	function ocultarArchivo(){
		if($("#id_tipo_campania option:selected").html()==='Archivo'){
			$("#archivo").show();
		}else{
			$("#archivo").hide();
		}
	};
	alert("hola");
});
