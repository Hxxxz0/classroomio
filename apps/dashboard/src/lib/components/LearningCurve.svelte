<script lang="ts">
  import { onMount } from 'svelte';

  export let data: { date: string; score: number }[] = [];
  export let width = 400;
  export let height = 200;

  let canvas: HTMLCanvasElement;

  function drawLearningCurve() {
    if (!canvas || !data.length) return;

    const ctx = canvas.getContext('2d');
    if (!ctx) return;

    const padding = { top: 20, right: 20, bottom: 40, left: 50 };
    const chartWidth = width - padding.left - padding.right;
    const chartHeight = height - padding.top - padding.bottom;

    // 清空画布
    ctx.clearRect(0, 0, width, height);

    // 计算数据范围
    const minScore = Math.min(...data.map(d => d.score));
    const maxScore = Math.max(...data.map(d => d.score));
    const scoreRange = maxScore - minScore || 1;

    // 绘制背景网格
    ctx.strokeStyle = '#f3f4f6';
    ctx.lineWidth = 1;

    // 水平网格线
    for (let i = 0; i <= 5; i++) {
      const y = padding.top + (chartHeight * i) / 5;
      ctx.beginPath();
      ctx.moveTo(padding.left, y);
      ctx.lineTo(padding.left + chartWidth, y);
      ctx.stroke();
    }

    // 垂直网格线
    for (let i = 0; i <= data.length - 1; i++) {
      const x = padding.left + (chartWidth * i) / (data.length - 1);
      ctx.beginPath();
      ctx.moveTo(x, padding.top);
      ctx.lineTo(x, padding.top + chartHeight);
      ctx.stroke();
    }

    // 绘制坐标轴
    ctx.strokeStyle = '#d1d5db';
    ctx.lineWidth = 2;
    
    // Y轴
    ctx.beginPath();
    ctx.moveTo(padding.left, padding.top);
    ctx.lineTo(padding.left, padding.top + chartHeight);
    ctx.stroke();

    // X轴
    ctx.beginPath();
    ctx.moveTo(padding.left, padding.top + chartHeight);
    ctx.lineTo(padding.left + chartWidth, padding.top + chartHeight);
    ctx.stroke();

    // 绘制Y轴标签
    ctx.fillStyle = '#6b7280';
    ctx.font = '12px Inter, sans-serif';
    ctx.textAlign = 'right';
    ctx.textBaseline = 'middle';

    for (let i = 0; i <= 5; i++) {
      const y = padding.top + (chartHeight * i) / 5;
      const score = maxScore - (scoreRange * i) / 5;
      ctx.fillText(score.toFixed(0), padding.left - 5, y);
    }

    // 绘制X轴标签
    ctx.textAlign = 'center';
    ctx.textBaseline = 'top';

    data.forEach((point, index) => {
      const x = padding.left + (chartWidth * index) / (data.length - 1);
      const date = new Date(point.date);
      const label = `${date.getMonth() + 1}/${date.getDate()}`;
      ctx.fillText(label, x, padding.top + chartHeight + 5);
    });

    // 绘制趋势线
    ctx.strokeStyle = '#3b82f6';
    ctx.lineWidth = 3;
    ctx.lineCap = 'round';
    ctx.lineJoin = 'round';

    ctx.beginPath();
    data.forEach((point, index) => {
      const x = padding.left + (chartWidth * index) / (data.length - 1);
      const y = padding.top + chartHeight - ((point.score - minScore) / scoreRange) * chartHeight;
      
      if (index === 0) {
        ctx.moveTo(x, y);
      } else {
        ctx.lineTo(x, y);
      }
    });
    ctx.stroke();

    // 绘制渐变填充
    const gradient = ctx.createLinearGradient(0, padding.top, 0, padding.top + chartHeight);
    gradient.addColorStop(0, 'rgba(59, 130, 246, 0.3)');
    gradient.addColorStop(1, 'rgba(59, 130, 246, 0)');

    ctx.fillStyle = gradient;
    ctx.beginPath();
    data.forEach((point, index) => {
      const x = padding.left + (chartWidth * index) / (data.length - 1);
      const y = padding.top + chartHeight - ((point.score - minScore) / scoreRange) * chartHeight;
      
      if (index === 0) {
        ctx.moveTo(x, y);
      } else {
        ctx.lineTo(x, y);
      }
    });
    ctx.lineTo(padding.left + chartWidth, padding.top + chartHeight);
    ctx.lineTo(padding.left, padding.top + chartHeight);
    ctx.closePath();
    ctx.fill();

    // 绘制数据点
    data.forEach((point, index) => {
      const x = padding.left + (chartWidth * index) / (data.length - 1);
      const y = padding.top + chartHeight - ((point.score - minScore) / scoreRange) * chartHeight;
      
      // 外圈
      ctx.beginPath();
      ctx.arc(x, y, 6, 0, 2 * Math.PI);
      ctx.fillStyle = '#3b82f6';
      ctx.fill();
      
      // 内圈
      ctx.beginPath();
      ctx.arc(x, y, 3, 0, 2 * Math.PI);
      ctx.fillStyle = '#ffffff';
      ctx.fill();
    });

    // 绘制轴标题
    ctx.fillStyle = '#374151';
    ctx.font = 'bold 14px Inter, sans-serif';
    ctx.textAlign = 'center';
    ctx.textBaseline = 'bottom';
    ctx.fillText('学习表现趋势', width / 2, 18);

    // Y轴标题
    ctx.save();
    ctx.translate(15, height / 2);
    ctx.rotate(-Math.PI / 2);
    ctx.font = '12px Inter, sans-serif';
    ctx.textAlign = 'center';
    ctx.fillText('得分', 0, 0);
    ctx.restore();
  }

  onMount(() => {
    drawLearningCurve();
  });

  $: if (canvas && data) {
    drawLearningCurve();
  }
</script>

<div class="flex flex-col items-center">
  <canvas 
    bind:this={canvas} 
    {width} 
    {height}
    class="border border-gray-200 rounded-lg bg-white"
  />
  
  <!-- 统计信息 -->
  {#if data.length > 0}
    <div class="mt-4 grid grid-cols-3 gap-4 text-xs text-center">
      <div>
        <div class="font-semibold text-blue-600">
          {Math.max(...data.map(d => d.score)).toFixed(1)}
        </div>
        <div class="text-gray-500">最高分</div>
      </div>
      <div>
        <div class="font-semibold text-green-600">
          {(data.reduce((sum, d) => sum + d.score, 0) / data.length).toFixed(1)}
        </div>
        <div class="text-gray-500">平均分</div>
      </div>
      <div>
        <div class="font-semibold text-purple-600">
          {data.length}
        </div>
        <div class="text-gray-500">记录数</div>
      </div>
    </div>
  {/if}
</div>