$(document).ready(function() {
    
    const $slider = $("#volumeSlider");
    const $output = $("#volumeValue");
    const $form = $("#volumeForm");
    const $hidden = $("#volumeHidden");
    const $btn_refresh = $(".btn-refresh");
    const $div_loading = $("#divLoading");
    const $btn_power = $(".btnCtl_power_toggle");
    const $stats_power = $("#stats_power");

    $('form').on('submit', function() {
        $div_loading.addClass('visible');
    })

    $btn_power.on('click', function() {
        if($stats_power.html() == 0) {
            $btn_power.html('Please wait...');
        }
    })

    function sliderToVolume(val) {
        return (val / 2) - 80; 
    }

    var initialVol = sliderToVolume($slider.val()).toFixed(1);
    $output.text(initialVol);
    $hidden.val("volume_" + initialVol);

    $slider.on("input", function() {
        const vol = sliderToVolume($(this).val()).toFixed(1);
        $output.text(vol);
        $hidden.val("volume_" + vol);
    });

    $slider.on("change", function() {
        $form.submit(); 
    });

    $btn_refresh.on('click', function() {
        location.reload();
    });

});
