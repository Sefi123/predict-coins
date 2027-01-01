import { useState } from 'react';
import { FlatList, Pressable, RefreshControl, ScrollView, View } from 'react-native';

import { useData } from '@/lib/data';
import type { News } from '@/lib/flags';
import { C, Mark, NewsRow, T } from '@/lib/ui';

const FILTERS: { label: string; keep: (n: News) => boolean }[] = [
  { label: 'All', keep: () => true },
  { label: 'Flagged', keep: (n) => n.level !== 'info' },
  { label: 'Crypto', keep: (n) => n.category === 'crypto' },
  { label: 'Exchanges', keep: (n) => n.category === 'exchange' },
  { label: 'Regulators', keep: (n) => n.category === 'regulator' },
  { label: 'World', keep: (n) => n.category === 'world' },
];

export default function NewsScreen() {
  const { news, live, refreshing, refresh } = useData();
  const [picked, setFilter] = useState<number | null>(null);
  const filter = picked ?? (news.some(FILTERS[1].keep) ? 1 : 0); // open on Flagged when anything is flagged
  const shown = news.filter(FILTERS[filter].keep);

  return (
    <FlatList
      style={{ backgroundColor: C.bottle }}
      contentContainerStyle={{ padding: 16, paddingBottom: 48, width: '100%', maxWidth: 640, alignSelf: 'center' }}
      data={shown}
      keyExtractor={(n) => String(n.id)}
      renderItem={({ item }) => <NewsRow n={item} />}
      refreshControl={<RefreshControl refreshing={refreshing} onRefresh={refresh} tintColor={C.amber} colors={[C.amber]} />}
      ListHeaderComponent={
        <View style={{ gap: 12, marginBottom: 8 }}>
          <View style={{ flexDirection: 'row', alignItems: 'center', gap: 8 }}>
            <Mark state={live ? 'active' : 'expired'} color={live ? C.green : C.faint} />
            <T v="meta" color={C.sub}>{live ? 'Live, checked every 2 minutes' : 'Offline, showing the last headlines'}</T>
          </View>
          <View style={{ flexDirection: 'row', gap: 16 }}>
            <View style={{ flexDirection: 'row', alignItems: 'center', gap: 6 }}><Mark state="active" color={C.red} /><T v="meta" color={C.sub}>suspends a call</T></View>
            <View style={{ flexDirection: 'row', alignItems: 'center', gap: 6 }}><Mark state="active" color={C.watch} /><T v="meta" color={C.sub}>check first</T></View>
            <View style={{ flexDirection: 'row', alignItems: 'center', gap: 6 }}><View style={{ width: 12, height: 2, backgroundColor: C.faint }} /><T v="meta" color={C.sub}>info</T></View>
          </View>
          <ScrollView horizontal showsHorizontalScrollIndicator={false} contentContainerStyle={{ gap: 8 }}>
            {FILTERS.map((f, i) => {
              const on = i === filter;
              return (
                <Pressable key={f.label} onPress={() => setFilter(i)} accessibilityRole="button" accessibilityState={{ selected: on }}
                  style={({ pressed }) => ({
                    minHeight: 40, marginVertical: 4, paddingHorizontal: 16, borderRadius: 8, justifyContent: 'center', borderWidth: 1,
                    borderColor: on ? C.amber : C.rule, backgroundColor: on ? C.amberTonal : pressed ? C.bottle2 : 'transparent',
                  })}>
                  <T v="meta" color={on ? C.amber : C.text}>{f.label}</T>
                </Pressable>
              );
            })}
          </ScrollView>
        </View>
      }
      ListEmptyComponent={<T color={C.sub}>{news.length ? 'No headlines match this filter.' : 'Loading headlines…'}</T>}
    />
  );
}
