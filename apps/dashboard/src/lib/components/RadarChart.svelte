<script lang="ts">
  import { onMount } from 'svelte';

  export let data: { subject: string; value: number; color: string }[] = [];
  export let size = 300;

  let canvas: HTMLCanvasElement;

  function drawRadarChart() {
    if (!canvas || !data.length) return;

    const ctx = canvas.getContext('2d');
    if (!ctx) return;

    const centerX = size / 2;
    const centerY = size / 2;
    const radius = size / 2 - 40;
    const numSides = data.length;

    // 清空画布
    ctx.clearRect(0, 0, size, size);

    // 绘制网格
    for (let i = 1; i <= 5; i++) {
      const gridRadius = (radius * i) / 5;
      ctx.beginPath();
      ctx.strokeStyle = '#e5e7eb';
      ctx.lineWidth = 1;
      
      for (let j = 0; j < numSides; j++) {
        const angle = (j * 2 * Math.PI) / numSides - Math.PI / 2;
        const x = centerX + Math.cos(angle) * gridRadius;
        const y = centerY + Math.sin(angle) * gridRadius;
        
        if (j === 0) {
          ctx.moveTo(x, y);
        } else {
          ctx.lineTo(x, y);
        }
      }
      ctx.closePath();
      ctx.stroke();
    }

    // 绘制轴线
    ctx.beginPath();
    ctx.strokeStyle = '#d1d5db';
    ctx.lineWidth = 1;
    
    for (let i = 0; i < numSides; i++) {
      const angle = (i * 2 * Math.PI) / numSides - Math.PI / 2;
      const x = centerX + Math.cos(angle) * radius;
      const y = centerY + Math.sin(angle) * radius;
      
      ctx.moveTo(centerX, centerY);
      ctx.lineTo(x, y);
    }
    ctx.stroke();

    // 绘制数据区域
    ctx.beginPath();
    ctx.fillStyle = 'rgba(59, 130, 246, 0.2)';
    ctx.strokeStyle = '#3b82f6';
    ctx.lineWidth = 2;

    for (let i = 0; i < data.length; i++) {
      const angle = (i * 2 * Math.PI) / numSides - Math.PI / 2;
      const value = Math.max(0, Math.min(1, data[i].value)); // 确保值在0-1之间
      const x = centerX + Math.cos(angle) * radius * value;
      const y = centerY + Math.sin(angle) * radius * value;
      
      if (i === 0) {
        ctx.moveTo(x, y);
      } else {
        ctx.lineTo(x, y);
      }
    }
    ctx.closePath();
    ctx.fill();
    ctx.stroke();

    // 绘制数据点
    for (let i = 0; i < data.length; i++) {
      const angle = (i * 2 * Math.PI) / numSides - Math.PI / 2;
      const value = Math.max(0, Math.min(1, data[i].value));
      const x = centerX + Math.cos(angle) * radius * value;
      const y = centerY + Math.sin(angle) * radius * value;
      
      ctx.beginPath();
      ctx.arc(x, y, 4, 0, 2 * Math.PI);
      ctx.fillStyle = data[i].color || '#3b82f6';
      ctx.fill();
      ctx.strokeStyle = '#ffffff';
      ctx.lineWidth = 2;
      ctx.stroke();
    }

    // 绘制标签
    ctx.fillStyle = '#374151';
    ctx.font = '12px Inter, sans-serif';
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';

    for (let i = 0; i < data.length; i++) {
      const angle = (i * 2 * Math.PI) / numSides - Math.PI / 2;
      const labelRadius = radius + 20;
      let x = centerX + Math.cos(angle) * labelRadius;
      let y = centerY + Math.sin(angle) * labelRadius;
      
      // 调整标签位置以避免重叠
      if (angle > -Math.PI / 2 && angle < Math.PI / 2) {
        ctx.textAlign = 'left';
        x += 5;
      } else {
        ctx.textAlign = 'right';
        x -= 5;
      }

      ctx.fillText(data[i].subject, x, y);
      
      // 在标签下方显示数值
      ctx.font = '10px Inter, sans-serif';
      ctx.fillStyle = '#6b7280';
      ctx.fillText(`${(data[i].value * 100).toFixed(0)}%`, x, y + 15);
      ctx.font = '12px Inter, sans-serif';
      ctx.fillStyle = '#374151';
    }
  }

  onMount(() => {
    drawRadarChart();
  });

  $: if (canvas && data) {
    drawRadarChart();
  }
</script>

<div class="flex flex-col items-center">
  <canvas 
    bind:this={canvas} 
    width={size} 
    height={size}
    class="border border-gray-200 rounded-lg bg-white"
  />
  
  <!-- 图例 -->
  <div class="mt-4 grid grid-cols-2 gap-2 text-xs">
    {#each data as item}
      <div class="flex items-center gap-2">
        <div 
          class="w-3 h-3 rounded-full" 
          style="background-color: {item.color || '#3b82f6'}"
        ></div>
        <span class="text-gray-700">{item.subject}: {(item.value * 100).toFixed(0)}%</span>
      </div>
    {/each}
  </div>
</div>