// Minimal JS for chart placeholders
window.onload = function() {
    // Placeholder for sales chart
    var salesChart = document.getElementById('sales-chart');
    if (salesChart && salesChart.getContext) {
        var ctx = salesChart.getContext('2d');
        ctx.strokeStyle = '#b6c08a';
        ctx.lineWidth = 3;
        ctx.beginPath();
        ctx.moveTo(10, 50);
        ctx.lineTo(50, 30);
        ctx.lineTo(90, 40);
        ctx.lineTo(130, 20);
        ctx.lineTo(170, 35);
        ctx.lineTo(210, 15);
        ctx.stroke();
    }
    // Placeholder for month chart
    var monthChart = document.getElementById('month-chart');
    if (monthChart && monthChart.getContext) {
        var ctx2 = monthChart.getContext('2d');
        ctx2.strokeStyle = '#23251f';
        ctx2.lineWidth = 3;
        ctx2.beginPath();
        ctx2.moveTo(10, 50);
        ctx2.lineTo(50, 20);
        ctx2.lineTo(90, 40);
        ctx2.lineTo(130, 30);
        ctx2.lineTo(170, 45);
        ctx2.lineTo(210, 25);
        ctx2.stroke();
    }
};
