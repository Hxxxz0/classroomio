<script lang="ts">
  export let data: { date: string; value: number }[] = [];
  export let maxValue = 10;

  // 获取过去几个月的日期网格
  function getCalendarGrid() {
    const weeks = [];
    const today = new Date();
    const startDate = new Date(today);
    startDate.setDate(today.getDate() - 90); // 显示过去90天

    let currentDate = new Date(startDate);
    // 调整到周一开始
    currentDate.setDate(currentDate.getDate() - currentDate.getDay() + 1);

    while (currentDate <= today) {
      const week = [];
      for (let i = 0; i < 7; i++) {
        week.push(new Date(currentDate));
        currentDate.setDate(currentDate.getDate() + 1);
      }
      weeks.push(week);
    }

    return weeks;
  }

  // 获取日期对应的数据值
  function getValueForDate(date: Date): number {
    const dateStr = date.toISOString().split('T')[0];
    const item = data.find(d => d.date === dateStr);
    return item ? item.value : 0;
  }

  // 获取颜色强度类名
  function getIntensityClass(value: number): string {
    if (value === 0) return 'bg-gray-100';
    const intensity = Math.min(Math.ceil((value / maxValue) * 4), 4);
    
    switch (intensity) {
      case 1: return 'bg-green-200';
      case 2: return 'bg-green-400';
      case 3: return 'bg-green-600';
      case 4: return 'bg-green-800';
      default: return 'bg-gray-100';
    }
  }

  // 获取月份标签
  function getMonthLabels() {
    const months = [];
    const grid = getCalendarGrid();
    
    for (let weekIndex = 0; weekIndex < grid.length; weekIndex++) {
      const firstDay = grid[weekIndex][0];
      const lastDay = grid[weekIndex][6];
      
      // 如果这周包含月份的第一天，显示月份标签
      if (firstDay.getDate() <= 7 || lastDay.getDate() <= 7) {
        const month = firstDay.getDate() <= 7 ? firstDay : lastDay;
        months.push({
          weekIndex,
          label: month.toLocaleDateString('zh-CN', { month: 'short' })
        });
      }
    }
    
    return months;
  }

  // 格式化日期显示
  function formatDate(date: Date): string {
    return date.toLocaleDateString('zh-CN', {
      year: 'numeric',
      month: 'long',
      day: 'numeric'
    });
  }

  // 计算统计数据
  function getStats() {
    const totalDays = data.length;
    const activeDays = data.filter(d => d.value > 0).length;
    const totalValue = data.reduce((sum, d) => sum + d.value, 0);
    const maxDay = data.reduce((max, d) => d.value > max.value ? d : max, { date: '', value: 0 });
    
    return {
      totalDays,
      activeDays,
      activeRate: totalDays > 0 ? (activeDays / totalDays * 100).toFixed(1) : '0',
      totalValue,
      maxDay
    };
  }

  $: calendarGrid = getCalendarGrid();
  $: monthLabels = getMonthLabels();
  $: stats = getStats();
</script>

<div class="bg-white p-6 rounded-xl border border-gray-200">
  <div class="mb-4">
    <h3 class="text-lg font-semibold text-gray-900 mb-2">📅 学习活跃度热力图</h3>
    <p class="text-sm text-gray-600">过去90天的学习打卡记录</p>
  </div>

  <!-- 热力图 -->
  <div class="mb-6 overflow-x-auto">
    <div class="relative min-w-max">
      <!-- 月份标签 -->
      <div class="flex mb-2 text-xs text-gray-500">
        {#each monthLabels as month}
          <div class="flex-shrink-0" style="margin-left: {month.weekIndex * 14}px; width: 42px;">
            {month.label}
          </div>
        {/each}
      </div>

      <!-- 星期标签和热力图网格 -->
      <div class="flex">
        <!-- 星期标签 -->
        <div class="flex flex-col text-xs text-gray-500 mr-2">
          <div class="h-3"></div> <!-- 顶部间距 -->
          {#each ['一', '二', '三', '四', '五', '六', '日'] as day, index}
            <div class="h-3 flex items-center" class:opacity-0={index % 2 === 0}>
              {day}
            </div>
          {/each}
        </div>

        <!-- 热力图网格 -->
        <div class="flex gap-1">
          {#each calendarGrid as week}
            <div class="flex flex-col gap-1">
              {#each week as date}
                {@const value = getValueForDate(date)}
                {@const isToday = date.toDateString() === new Date().toDateString()}
                {@const isFuture = date > new Date()}
                
                <div 
                  class="w-3 h-3 rounded-sm transition-all duration-200 hover:scale-125 cursor-pointer relative group
                    {getIntensityClass(value)}
                    {isToday ? 'ring-2 ring-blue-500 ring-offset-1' : ''}
                    {isFuture ? 'opacity-30' : ''}
                  "
                  title="{formatDate(date)}: {value} 次打卡"
                >
                  <!-- 悬停提示 -->
                  <div class="
                    absolute bottom-full left-1/2 transform -translate-x-1/2 mb-2 px-2 py-1 
                    bg-gray-900 text-white text-xs rounded opacity-0 group-hover:opacity-100 
                    transition-opacity duration-200 pointer-events-none z-10 whitespace-nowrap
                  ">
                    {formatDate(date)}<br/>
                    {value} 次学习打卡
                  </div>
                </div>
              {/each}
            </div>
          {/each}
        </div>
      </div>

      <!-- 图例 -->
      <div class="flex items-center justify-between mt-4 text-xs text-gray-500">
        <span>较少</span>
        <div class="flex items-center gap-1">
          <div class="w-3 h-3 bg-gray-100 rounded-sm"></div>
          <div class="w-3 h-3 bg-green-200 rounded-sm"></div>
          <div class="w-3 h-3 bg-green-400 rounded-sm"></div>
          <div class="w-3 h-3 bg-green-600 rounded-sm"></div>
          <div class="w-3 h-3 bg-green-800 rounded-sm"></div>
        </div>
        <span>较多</span>
      </div>
    </div>
  </div>

  <!-- 统计信息 -->
  <div class="grid grid-cols-2 md:grid-cols-4 gap-4 text-center">
    <div class="bg-blue-50 rounded-lg p-3">
      <div class="text-2xl font-bold text-blue-600">{stats.activeDays}</div>
      <div class="text-sm text-blue-700">活跃天数</div>
    </div>
    <div class="bg-green-50 rounded-lg p-3">
      <div class="text-2xl font-bold text-green-600">{stats.activeRate}%</div>
      <div class="text-sm text-green-700">活跃率</div>
    </div>
    <div class="bg-purple-50 rounded-lg p-3">
      <div class="text-2xl font-bold text-purple-600">{stats.totalValue}</div>
      <div class="text-sm text-purple-700">总打卡数</div>
    </div>
    <div class="bg-orange-50 rounded-lg p-3">
      <div class="text-2xl font-bold text-orange-600">{stats.maxDay.value}</div>
      <div class="text-sm text-orange-700">最高单日</div>
    </div>
  </div>

  <!-- 最佳表现日 -->
  {#if stats.maxDay.value > 0}
    <div class="mt-4 p-3 bg-gradient-to-r from-yellow-50 to-orange-50 rounded-lg border border-yellow-200">
      <div class="flex items-center gap-2">
        <span class="text-yellow-600">🏆</span>
        <span class="text-sm font-medium text-yellow-800">
          最佳学习日：{new Date(stats.maxDay.date).toLocaleDateString('zh-CN')} 
          ({stats.maxDay.value} 次打卡)
        </span>
      </div>
    </div>
  {/if}
</div>