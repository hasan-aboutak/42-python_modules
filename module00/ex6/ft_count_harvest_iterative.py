'''************************************************************************* */
/*                                                                           */
/*                                                       :::      ::::::::   */
/*   ft_count_harvest_iterative.py                      :+:      :+:    :+:  */
/*                                                    +:+ +:+         +:+    */
/*   By: habou-ta <habou-ta@student.42warsaw.pl>    +#+  +:+       +#+       */
/*                                                +#+#+#+#+#+   +#+          */
/*   Created: 2026/03/13 19:12:00 by habou-ta          #+#    #+#            */
/*   Updated: 2026/03/13 19:12:00 by habou-ta         ###   ########.fr      */
/*                                                                           */
/* ************************************************************************ '''


def ft_count_harvest_iterative():
    harvest_day = int(input("Days until harvest: "))
    for day in range(1, harvest_day + 1):
        print(f"Day {day}")
    print("Harvest time!")
