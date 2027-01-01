import { Tabs } from 'expo-router';
import { useWindowDimensions, View, type ColorValue } from 'react-native';

import { useData } from '@/lib/data';
import { coinFlags } from '@/lib/flags';
import { C, Icon, type IconName } from '@/lib/ui';

// Material 3 active indicator: a tonal pill behind the selected icon.
const icon = (name: IconName) => ({ color, focused }: { color: ColorValue; focused: boolean }) => ( // eslint-disable-line react/display-name
  <View style={{ paddingHorizontal: 20, paddingVertical: 4, borderRadius: 16, backgroundColor: focused ? C.amberTonal : 'transparent' }}>
    <Icon name={name} size={24} color={String(color)} />
  </View>
);

export default function TabLayout() {
  const { run, news } = useData();
  const rail = useWindowDimensions().width >= 960; // navigation rail on wide screens, bottom bar on phones
  const suspended = run ? Object.values(coinFlags(news, run)).filter((f) => f.level === 'alert').length : 0;
  return (
    <Tabs
      screenOptions={{
        tabBarActiveTintColor: C.amber,
        tabBarInactiveTintColor: C.sub,
        tabBarPosition: rail ? 'left' : 'bottom',
        tabBarVariant: rail ? 'material' : 'uikit',
        tabBarStyle: rail ? { backgroundColor: C.bottle2, borderRightColor: C.rule } : { backgroundColor: C.bottle2, borderTopColor: C.rule, height: 80, paddingTop: 10 },
        tabBarLabelStyle: { fontSize: 12, fontWeight: '600' },
        tabBarBadgeStyle: { backgroundColor: C.redBand, color: C.onRed },
        headerStyle: { backgroundColor: C.bottle2 },
        headerShadowVisible: false,
        headerTintColor: C.text,
        headerTitleStyle: { fontSize: 20, fontWeight: '700' },
        sceneStyle: { backgroundColor: C.bottle },
      }}>
      <Tabs.Screen name="index" options={{ title: 'Calls', tabBarIcon: icon('calls') }} />
      <Tabs.Screen name="news" options={{ title: 'News', tabBarIcon: icon('news'), tabBarBadge: suspended || undefined }} />
      <Tabs.Screen name="method" options={{ title: 'How it works', tabBarIcon: icon('method') }} />
    </Tabs>
  );
}
