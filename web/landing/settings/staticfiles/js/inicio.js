$(document).ready(function(){
    $ ('.open-popup-contacto').magnificPopup({ type : 'inline' , midClick : true});
    
    $('.collapse').on('show.bs.collapse hide.bs.collapse', function(e) {
        e.preventDefault();
    });
    $('[data-toggle="collapse"]').on('click', function(e) {
        e.preventDefault();
    $($(this).data('target')).toggleClass('in');
    });
});
