<script lang="ts">
  import { onMount } from 'svelte';
  import RadarChart from '$lib/components/RadarChart.svelte';
  import LearningCurve from '$lib/components/LearningCurve.svelte';
  import HeatmapCalendar from '$lib/components/HeatmapCalendar.svelte';

  // 雷达图数据
  const radarData = [
    { subject: '数学', value: 0.85, color: '#ef4444' },
    { subject: '语文', value: 0.72, color: '#f59e0b' },
    { subject: '英语', value: 0.68, color: '#10b981' },
    { subject: '物理', value: 0.76, color: '#3b82f6' },
    { subject: '化学', value: 0.63, color: '#8b5cf6' },
    { subject: '生物', value: 0.79, color: '#f97316' }
  ];

  // 学习曲线数据 - 生成过去30天的数据
  function generateLearningCurveData() {
    const data = [];
    for (let i = 29; i >= 0; i--) {
      const date = new Date();
      date.setDate(date.getDate() - i);
      const score = Math.max(5, Math.min(10, 7 + Math.sin(i * 0.3) * 2 + Math.random() * 1.5));
      data.push({
        date: date.toISOString().split('T')[0],
        score: parseFloat(score.toFixed(1))
      });
    }
    return data;
  }

  // 热力图数据 - 生成过去90天的打卡记录
  function generateHeatmapData() {
    const data = [];
    for (let i = 89; i >= 0; i--) {
      const date = new Date();
      date.setDate(date.getDate() - i);
      const value = Math.random() > 0.3 ? Math.floor(Math.random() * 8) + 1 : 0;
      data.push({
        date: date.toISOString().split('T')[0],
        value
      });
    }
    return data;
  }

  const learningCurveData = generateLearningCurveData();
  const heatmapData = generateHeatmapData();

  // AI诊断报告内容
  const aiDiagnosis = {
    summary: "根据最近30天的学习数据分析，你在理科方面表现优秀，特别是数学和生物。语文和英语有提升空间，建议加强阅读理解和词汇积累。整体学习态度积极，打卡频率较高，建议保持现有的学习节奏。",
    strengths: [
      "数学逻辑思维能力强，函数和几何掌握较好",
      "生物知识体系完整，实验理解深入",
      "学习习惯良好，能够坚持每日打卡",
      "问题解决能力不断提升"
    ],
    improvements: [
      "语文阅读理解需要加强，建议多读经典文学作品",
      "英语词汇量有待提升，可以制定背单词计划",
      "化学计算题正确率偏低，需要多练习",
      "时间管理可以优化，避免拖延学习任务"
    ],
    recommendations: [
      "每天安排30分钟阅读时间，提升语文素养",
      "使用记忆卡片方法背英语单词，每天50个",
      "针对化学薄弱点，建议观看相关教学视频",
      "制定详细的学习计划，设置提醒避免拖延"
    ]
  };

  // 计算总体学习表现
  function calculateOverallStats() {
    const avgSubjectScore = radarData.reduce((sum, item) => sum + item.value, 0) / radarData.length;
    const avgLearningScore = learningCurveData.reduce((sum, item) => sum + item.score, 0) / learningCurveData.length;
    const totalCheckIns = heatmapData.reduce((sum, item) => sum + item.value, 0);
    const activeCheckInDays = heatmapData.filter(item => item.value > 0).length;
    
    return {
      overallRating: ((avgSubjectScore * 100 + avgLearningScore * 10) / 2).toFixed(0),
      avgSubjectScore: (avgSubjectScore * 100).toFixed(0),
      avgLearningScore: avgLearningScore.toFixed(1),
      totalCheckIns,
      activeCheckInDays,
      checkInRate: (activeCheckInDays / heatmapData.length * 100).toFixed(1)
    };
  }

  $: stats = calculateOverallStats();

  // 获取成就和徽章
  function getAchievements() {
    const achievements = [];
    
    if (parseInt(stats.checkInRate) >= 80) {
      achievements.push({ title: '坚持不懈', icon: '🏆', description: '打卡率超过80%' });
    }
    
    if (parseInt(stats.avgSubjectScore) >= 75) {
      achievements.push({ title: '学霸风范', icon: '📚', description: '综合学科表现优秀' });
    }
    
    if (stats.totalCheckIns >= 200) {
      achievements.push({ title: '勤奋之星', icon: '⭐', description: '累计打卡超过200次' });
    }
    
    if (radarData.some(item => item.value >= 0.8)) {
      achievements.push({ title: '单科达人', icon: '🎯', description: '单科表现突出' });
    }
    
    return achievements;
  }

  $: achievements = getAchievements();

  // 生成详细报告
  function generateDetailedReport() {
    alert('正在生成详细的AI学情分析报告...（功能开发中）');
  }

  // 分享报告
  function shareReport() {
    alert('报告分享功能开发中...');
  }
</script>

<svelte:head>
  <title>个人学习分析报告</title>
</svelte:head>

<div class="min-h-screen bg-gray-50 py-6">
  <div class="max-w-7xl mx-auto px-4">
    <!-- 页面标题 -->
    <div class="mb-8">
      <h1 class="text-3xl font-bold text-gray-900 mb-2">📊 个人学习分析报告</h1>
      <p class="text-gray-600">基于AI分析的学习表现诊断与成长建议</p>
    </div>

    <!-- 总体概览卡片 -->
    <div class="grid grid-cols-1 md:grid-cols-4 gap-6 mb-8">
      <div class="bg-gradient-to-r from-blue-500 to-blue-600 text-white p-6 rounded-xl">
        <div class="flex items-center justify-between">
          <div>
            <p class="text-blue-100 text-sm">综合评分</p>
            <p class="text-3xl font-bold">{stats.overallRating}</p>
          </div>
          <div class="text-4xl opacity-80">🎯</div>
        </div>
      </div>
      
      <div class="bg-gradient-to-r from-green-500 to-green-600 text-white p-6 rounded-xl">
        <div class="flex items-center justify-between">
          <div>
            <p class="text-green-100 text-sm">学科平均</p>
            <p class="text-3xl font-bold">{stats.avgSubjectScore}%</p>
          </div>
          <div class="text-4xl opacity-80">📚</div>
        </div>
      </div>
      
      <div class="bg-gradient-to-r from-purple-500 to-purple-600 text-white p-6 rounded-xl">
        <div class="flex items-center justify-between">
          <div>
            <p class="text-purple-100 text-sm">学习得分</p>
            <p class="text-3xl font-bold">{stats.avgLearningScore}</p>
          </div>
          <div class="text-4xl opacity-80">📈</div>
        </div>
      </div>
      
      <div class="bg-gradient-to-r from-orange-500 to-orange-600 text-white p-6 rounded-xl">
        <div class="flex items-center justify-between">
          <div>
            <p class="text-orange-100 text-sm">打卡率</p>
            <p class="text-3xl font-bold">{stats.checkInRate}%</p>
          </div>
          <div class="text-4xl opacity-80">✅</div>
        </div>
      </div>
    </div>

    <!-- AI诊断摘要 -->
    <div class="bg-white rounded-xl shadow-sm border border-gray-200 p-6 mb-8">
      <div class="flex items-start gap-4">
        <div class="flex-shrink-0">
          <div class="w-12 h-12 bg-gradient-to-r from-indigo-500 to-purple-600 rounded-xl flex items-center justify-center text-white text-xl">
            🤖
          </div>
        </div>
        <div class="flex-1">
          <h3 class="text-xl font-semibold text-gray-900 mb-3">AI Chief Analyst Diagnosis</h3>
          <p class="text-gray-700 leading-relaxed text-lg">{aiDiagnosis.summary}</p>
          
          <div class="flex gap-3 mt-4">
            <button
              on:click={generateDetailedReport}
              class="px-4 py-2 bg-indigo-500 hover:bg-indigo-600 text-white text-sm font-medium rounded-lg transition-colors"
            >
              📄 查看详细报告
            </button>
            <button
              on:click={shareReport}
              class="px-4 py-2 border border-gray-300 text-gray-700 hover:bg-gray-50 text-sm font-medium rounded-lg transition-colors"
            >
              🔗 分享报告
            </button>
          </div>
        </div>
      </div>
    </div>

    <!-- 主要图表区域 -->
    <div class="grid grid-cols-1 lg:grid-cols-2 gap-8 mb-8">
      <!-- 学科能力雷达图 -->
      <div class="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
        <h3 class="text-lg font-semibold text-gray-900 mb-4">🎯 学科能力分析</h3>
        <div class="flex justify-center">
          <RadarChart data={radarData} size={350} />
        </div>
      </div>

      <!-- 学习表现曲线 -->
      <div class="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
        <h3 class="text-lg font-semibold text-gray-900 mb-4">📈 学习表现趋势</h3>
        <div class="flex justify-center">
          <LearningCurve data={learningCurveData} width={400} height={280} />
        </div>
      </div>
    </div>

    <!-- 学习热力图 -->
    <div class="mb-8">
      <HeatmapCalendar data={heatmapData} />
    </div>

    <!-- 优势与改进建议 -->
    <div class="grid grid-cols-1 lg:grid-cols-2 gap-8 mb-8">
      <!-- 优势分析 -->
      <div class="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
        <h3 class="text-lg font-semibold text-gray-900 mb-4 flex items-center gap-2">
          💪 学习优势
        </h3>
        <div class="space-y-3">
          {#each aiDiagnosis.strengths as strength}
            <div class="flex items-start gap-3">
              <div class="w-2 h-2 bg-green-500 rounded-full mt-2 flex-shrink-0"></div>
              <p class="text-gray-700 text-sm leading-relaxed">{strength}</p>
            </div>
          {/each}
        </div>
      </div>

      <!-- 改进建议 -->
      <div class="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
        <h3 class="text-lg font-semibold text-gray-900 mb-4 flex items-center gap-2">
          🚀 改进建议
        </h3>
        <div class="space-y-3">
          {#each aiDiagnosis.improvements as improvement}
            <div class="flex items-start gap-3">
              <div class="w-2 h-2 bg-blue-500 rounded-full mt-2 flex-shrink-0"></div>
              <p class="text-gray-700 text-sm leading-relaxed">{improvement}</p>
            </div>
          {/each}
        </div>
      </div>
    </div>

    <!-- 学习建议 -->
    <div class="bg-white rounded-xl shadow-sm border border-gray-200 p-6 mb-8">
      <h3 class="text-lg font-semibold text-gray-900 mb-4 flex items-center gap-2">
        💡 个性化学习建议
      </h3>
      <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
        {#each aiDiagnosis.recommendations as recommendation, index}
          <div class="p-4 bg-gradient-to-r from-blue-50 to-indigo-50 rounded-lg border border-blue-200">
            <div class="flex items-start gap-3">
              <div class="w-6 h-6 bg-blue-500 text-white rounded-full flex items-center justify-center text-xs font-bold flex-shrink-0">
                {index + 1}
              </div>
              <p class="text-blue-800 text-sm leading-relaxed">{recommendation}</p>
            </div>
          </div>
        {/each}
      </div>
    </div>

    <!-- 成就徽章 -->
    {#if achievements.length > 0}
      <div class="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
        <h3 class="text-lg font-semibold text-gray-900 mb-4 flex items-center gap-2">
          🏆 学习成就
        </h3>
        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
          {#each achievements as achievement}
            <div class="text-center p-4 bg-gradient-to-b from-yellow-50 to-orange-50 rounded-lg border-2 border-yellow-200">
              <div class="text-4xl mb-2">{achievement.icon}</div>
              <h4 class="font-semibold text-yellow-800 mb-1">{achievement.title}</h4>
              <p class="text-xs text-yellow-700">{achievement.description}</p>
            </div>
          {/each}
        </div>
      </div>
    {/if}
  </div>
</div>